"""The labels for search engines repeat what the pages already say, and nothing private."""
import html
import json
import re
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import build
from scripts.addresses import load_site

LABELS = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def labels(page): return [json.loads(found) for found in LABELS.findall(build.render(page))]


class LabelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.address = load_site()['address']
        cls.profile = json.loads(build.read('data/profile.json')); cls.career = build.load_career()

    def test_pages_with_labels(self):
        for page in (*build.PAGES, build.NOT_FOUND):
            found = labels(page)
            self.assertEqual(len(found), page in ('home', 'about', 'publications'), page)
            for data in found: self.assertEqual(data['@context'], 'https://schema.org')

    def test_topics(self):
        """Each topic page shows its keywords, and its labels name the same ones."""
        topics = [r for r in build.load_content(build.load()[0])['research'] if 'children' not in r]
        self.assertEqual({'research/'+r['id'] for r in topics}, set(build.research_routes(build.load()[0])))
        for topic in topics:
            page = 'research/'+topic['id']; found, = labels(page)[0]['@graph']; main = build.render(page).split('<main')[1].split('</main>')[0]
            self.assertEqual((found['url'], found['name'], found['description'], found['keywords']), (f'{self.address}{page}/', topic['title'], topic['overview'], topic['keywords']))
            self.assertIn(f'<b>Keywords:</b> {html.escape(", ".join(topic["keywords"]))}</p>', main); self.assertIn(html.escape(topic['overview']), main)

    def test_person(self):
        site, person = labels('home')[0]['@graph']; about, = labels('about')[0]['@graph']
        self.assertEqual((site['@type'], site['url'], about['@type'], about['url']), ('WebSite', self.address, 'ProfilePage', self.address+'about/'))
        self.assertEqual(about['mainEntity'], person); self.assertEqual(site['about'], {'@id': person['@id']})
        current = [p for p in self.career['positions'] if p['kind'] == 'faculty' and p['end'] is None]
        self.assertEqual([w['name'] for w in person['worksFor']], [p['organization'] for p in current]); self.assertEqual(person['jobTitle'], current[0]['title'])
        self.assertEqual([a['name'] for a in person['alumniOf']], [e['institution'] for e in self.career['education']])
        known = [u for group in ('scholarly', 'social') for u in self.profile[group].values() if u]
        self.assertEqual(person['sameAs'], known); self.assertIn(person['identifier']['value'], self.profile['scholarly']['orcid'])
        self.assertTrue((ROOT/person['image'].removeprefix(self.address)).is_file())
        self.assertEqual(set(person), {'@type', '@id', 'name', 'honorificSuffix', 'url', 'image', 'jobTitle', 'worksFor', 'alumniOf', 'knowsAbout', 'identifier', 'sameAs'})
        for page in ('home', 'about', 'publications'): self.assertNotRegex(json.dumps(labels(page)), r'[\w.]+@[\w-]+\.\w|"email"|"telephone"|"address"')

    def test_papers(self):
        page = build.render('publications'); listed = labels('publications')[0]['@graph'][0]['mainEntity']
        papers = [row['item'] for row in listed['itemListElement']]
        shown = re.findall(r'<h3[^>]*>(.*?)</h3>', page.split('id="paper-years"')[1].split('</main>')[0], re.S)
        shown = {html.unescape(re.sub('<[^>]+>', '', title)).strip() for title in shown}
        self.assertEqual(listed['numberOfItems'], len(papers)); self.assertEqual([r['position'] for r in listed['itemListElement']], list(range(1, len(papers)+1)))
        self.assertLessEqual({p['name'] for p in papers if p['@type'] != 'Book'}, shown); self.assertEqual(len({p['name'] for p in papers}), len(papers))
        owner = self.address+'#person'
        for paper in papers:
            with self.subTest(paper['name']):
                self.assertEqual([a.get('@id') for a in paper['author']].count(owner), 1)
                self.assertFalse([a for a in paper['author'] if ',' in a['name']])
                self.assertRegex(paper['datePublished'], r'^20\d\d(-\d\d)?$')
                for address in (paper['url'], *paper.get('sameAs', [])): self.assertIn(f'href="{html.escape(address)}"', page)


if __name__ == '__main__': unittest.main()
