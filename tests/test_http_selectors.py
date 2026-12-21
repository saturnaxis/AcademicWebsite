from pathlib import Path
from html.parser import HTMLParser
import unittest
from urllib.parse import urljoin
from scripts.build import build
ROOT=Path(__file__).resolve().parents[1]
class Navigation(HTMLParser):
    def __init__(self,html):
        super().__init__();self.main=0;self.inside=False;self.links=[];self.feed(html)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='nav':
            self.inside=a.get('aria-label')=='Main navigation'
            self.main+=int(self.inside)
        if tag=='a' and self.inside:self.links.append(a.get('href'))
    def handle_endtag(self,tag):
        if tag=='nav':self.inside=False
class HTTPSelectors(unittest.TestCase):
    def test_primary_navigation_on_all_pages(self):
        build(ROOT/'_site')
        base='https://example.test/AcademicWebsite/'
        targets=['index.html','teaching/','research/','publications/','games/','about/']
        for route in ('',*targets[1:],'teaching/dashboard/'):
            with self.subTest(route=route):
                nav=Navigation((ROOT/'_site'/route/'index.html').read_text())
                self.assertEqual(nav.main,1)
                self.assertEqual([urljoin(base+route,x) for x in nav.links],[base+x for x in targets])
