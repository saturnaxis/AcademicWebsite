"""The site's public address: canonical links, previews, icons, site map and the page for missing addresses."""
import json
import struct
import sys
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urljoin
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import build
from scripts import addresses

DOMAIN = {'address': 'https://www.example.org/', 'searchable': True}


class Head(HTMLParser):
    def __init__(self, markup):
        super().__init__(); self.meta = {}; self.links = []; self.local = []; self.feed(markup)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'meta' and (a.get('name') or a.get('property')):
            key = a.get('name') or a['property']
            assert key not in self.meta, key
            self.meta[key] = a['content']
        if tag == 'link': self.links.append(a)
        if tag in ('a', 'link', 'script', 'img'):
            url = a.get('href') or a.get('src')
            if url and not url.startswith(('https:', '#')): self.local.append(url)
    def rel(self, name): return [a for a in self.links if a['rel'] == name]


class AddressTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = addresses.load_site()
        cls.pages = (*build.PAGES, *build.research_routes(build.load()[0]))

    def test_settings(self):
        addresses.validate_site(self.site); addresses.validate_site(DOMAIN)
        for change in (dict(address='http://www.example.org/'), dict(address='https://www.example.org'), dict(address='https://www.example.org/?a=1'),
                       dict(address='https://www.example.org/a"b/'), dict(address=None), dict(searchable='false'), dict(secret='x')):
            with self.subTest(change=change), self.assertRaises(ValueError): addresses.validate_site({**DOMAIN, **change})
        for missing in DOMAIN:
            with self.assertRaises(ValueError): addresses.validate_site({k: v for k, v in DOMAIN.items() if k != missing})
        self.assertEqual(addresses.site_path(DOMAIN), '/')
        self.assertEqual(addresses.site_path({**DOMAIN, 'address': 'https://a.github.io/Site/'}), '/Site/')

    def test_each_page_names_its_own_address(self):
        seen = set()
        for page in self.pages:
            head = Head(build.render(page)); address = self.site['address'] + ('' if page == 'home' else page + '/')
            self.assertEqual([a['href'] for a in head.rel('canonical')], [address])
            self.assertEqual(head.meta['og:url'], address); seen.add(address)
            self.assertEqual(head.meta['og:description'], head.meta['description']); self.assertTrue(head.meta['og:title'])
            self.assertEqual(head.meta['twitter:card'], 'summary_large_image')
            self.assertEqual('robots' in head.meta, not self.site['searchable'])
        self.assertEqual(len(seen), len(self.pages))
        self.assertEqual(Head(build.render('home')).meta['og:title'], 'Billy Quarles, PhD')

    def test_preview_picture_and_icons(self):
        head = Head(build.render('about/cv'))
        picture = head.meta['og:image']; self.assertTrue(picture.startswith(self.site['address']))
        data = (ROOT/picture.removeprefix(self.site['address'])).read_bytes()
        self.assertLess(len(data), 300_000)  # Some services skip larger pictures.
        at = 2
        while data[at+1] not in (0xC0, 0xC2): at += 2 + struct.unpack('>H', data[at+2:at+4])[0]
        height, width = struct.unpack('>HH', data[at+5:at+9])
        self.assertEqual((str(width), str(height)), (head.meta['og:image:width'], head.meta['og:image:height'])); self.assertEqual((width, height), (1200, 630))
        self.assertTrue(head.meta['og:image:alt'])
        for page, up in (('home', ''), ('teaching', '../'), ('about/cv', '../../')):
            head = Head(build.render(page)); icons = [a['href'] for a in head.rel('icon') + head.rel('apple-touch-icon')]
            self.assertEqual(icons, [up + 'assets/images/' + n for n in ('icon.svg', 'icon-48.png', 'icon-180.png')])
        for size in (48, 180):
            self.assertEqual(struct.unpack('>II', (ROOT/f'assets/images/icon-{size}.png').read_bytes()[16:24]), (size, size))

    def test_missing_page_works_at_any_depth(self):
        head = Head(build.render(addresses.NOT_FOUND)); path = addresses.site_path(self.site)
        self.assertEqual(head.meta['robots'], 'noindex, follow'); self.assertEqual(head.rel('canonical'), []); self.assertNotIn('og:url', head.meta)
        self.assertTrue(head.local)
        for url in head.local: self.assertTrue(url.startswith(path), url)
        for page in ('', 'teaching/', 'research/', 'publications/', 'games/', 'about/', 'about/cv/'): self.assertIn(path + page, head.local)

    def test_built_files(self):
        def built(site):
            with TemporaryDirectory() as tmp, patch.object(addresses, 'load_site', lambda: site), patch.object(build, 'load_site', lambda: site):
                out = Path(tmp); build.build(out)
                locations = [e.text for e in ET.parse(out/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
                self.assertEqual(locations, [site['address'] + ('' if p == 'home' else p + '/') for p in self.pages])
                for address in locations: self.assertTrue((out/address.removeprefix(site['address'])/'index.html').is_file(), address)
                robots = (out/'robots.txt').read_text()
                self.assertIn(f"Sitemap: {site['address']}sitemap.xml\n", robots); self.assertNotIn('Disallow', robots)
                for old, new in addresses.MOVED.items():
                    markup = (out/old/'index.html').read_text(); head = Head(markup)
                    self.assertEqual(head.rel('canonical')[0]['href'], site['address'] + new.split('#')[0])
                    self.assertEqual(urljoin(site['address'] + old + '/', head.local[0]), site['address'] + new)
                    self.assertIn(f'content="0;url={head.local[0]}"', markup)
                hidden = [p.relative_to(out).as_posix() for p in sorted(out.rglob('*.html')) if 'noindex' in p.read_text()]
                missing = Head((out/'404.html').read_text()); self.assertTrue(all(u.startswith(addresses.site_path(site)) for u in missing.local))
                self.assertTrue(all('?v=' in u for u in missing.local if u.split('?')[0].endswith(('.css', '.js'))))
                return hidden, len(list(out.rglob('*.html')))
        hidden, total = built({**self.site, 'searchable': False}); self.assertEqual(len(hidden), total)
        # On its own domain, open to search engines, only the page for missing addresses stays out of the results.
        self.assertEqual(built(DOMAIN)[0], ['404.html'])


if __name__ == '__main__': unittest.main()
