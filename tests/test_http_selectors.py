import os
from pathlib import Path
from html.parser import HTMLParser
import unittest
from urllib.parse import urljoin
from scripts.build import build, load, research_routes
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
        if os.environ.get('ACADEMICWEBSITE_PREBUILT')!='1': build(ROOT/'_site')
        base='https://example.test/AcademicWebsite/'
        targets=['index.html','teaching/','research/','publications/','games/','about/']
        for route in ('',*targets[1:],'teaching/dashboard/',*(r+'/' for r in research_routes(load()[0]))):
            with self.subTest(route=route):
                nav=Navigation((ROOT/'_site'/route/'index.html').read_text())
                self.assertEqual(nav.main,1)
                self.assertEqual([urljoin(base+route,x) for x in nav.links],[base+x for x in targets])

    def test_course_browser_contract(self):
        from course_contract import course_groups, course_columns
        from scripts import build as builder, content
        projects,_=builder.load()
        data=content.load(projects)
        groups=course_groups()
        self.assertEqual(list(map(len,groups.values())),[8,9,4])
        self.assertEqual([i for ids in groups.values() for i in ids],[c['id'] for c in data['courses']])
        html=builder.render('teaching')
        class Cards(HTMLParser):
            def __init__(self):
                super().__init__(); self.ids=[]
            def handle_starttag(self,tag,attrs):
                a=dict(attrs)
                if 'course-card' in a.get('class','').split(): self.ids.append(a['id'])
        parser=Cards();parser.feed(html)
        self.assertEqual(parser.ids,[i for ids in groups.values() for i in ids])
        for institution in groups:
            for width in (1440,768,390,320):
                self.assertEqual(course_columns(institution,width),1 if institution.startswith('University of Nebraska') or width<=600 else 2)
        for name in ('http_browser.py','unk_browser.py'):
            self.assertIn('course_groups()', (ROOT/'tests'/name).read_text())
