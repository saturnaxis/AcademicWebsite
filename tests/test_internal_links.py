import os
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import unittest
from scripts.addresses import site_path
from scripts.build import build
ROOT=Path(__file__).resolve().parents[1]
class Markup(HTMLParser):
    def __init__(self,path):
        super().__init__();self.ids=set();self.links=[];self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for k in ('href','src','data-fallback'):
            if a.get(k):self.links.append(a[k])
class InternalLinks(unittest.TestCase):
    def test_generated_local_destinations(self):
        if os.environ.get("ACADEMICWEBSITE_PREBUILT")!="1": build(ROOT/"_site")
        site=ROOT/'_site'; root=site_path()
        for page in site.rglob('*.html'):
            for link in Markup(page).links:
                u=urlsplit(link)
                if u.scheme or u.netloc:continue
                dest=(site/unquote(u.path.removeprefix(root)) if u.path.startswith(root) else page.parent/unquote(u.path)).resolve() if u.path else page
                if dest.is_dir():dest=dest/'index.html'
                self.assertTrue(dest.is_relative_to(site) and dest.is_file(),f'{page}: {link}')
                if u.fragment == "contact" and "contact-dialog" in Markup(dest).ids:continue
                if u.fragment and dest.suffix=='.html':self.assertIn(unquote(u.fragment),Markup(dest).ids,f'{page}: {link}')
