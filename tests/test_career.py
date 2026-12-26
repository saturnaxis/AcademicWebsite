import copy, html, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from scripts import build
from scripts.career import load_career, validate_career
from scripts.papers import all_papers, load_papers
EMAIL=r'[\w.+-]+@[\w-]+\.[\w.]+|mailto:'

def main_of(page): return build.render(page).split('<main')[1].split('</main>')[0]

class CareerTests(unittest.TestCase):
    def setUp(self): self.data=load_career()

    def test_invalid_records_stop_the_build(self):
        for group,change in (('education',dict(year='2012')),('education',dict(supervisors=[])),('education',dict(degree='')),('positions',dict(kind='other')),('positions',dict(start='2024')),
                             ('positions',dict(end='2001-01')),('positions',dict(id='vsu')),('positions',dict(office='Room 1')),('positions',dict(place='person@example.edu')),
                             ('honors',dict(year='x')),('collaborations',dict(groups=[])),('collaborations',dict(end=1995)),('service',dict(roles=[])),('service',dict(roles=[dict(level='x')]))):
            data=copy.deepcopy(self.data); data[group][0].update(change)
            with self.subTest(group=group,change=change),self.assertRaises(ValueError): validate_career(data)
        swapped=copy.deepcopy(self.data); swapped['positions'].reverse()
        for data in (swapped,dict(self.data,email='x'),dict(self.data,interests=[]),dict(self.data,reviewing={'journals':['Icarus']})):
            with self.assertRaises(ValueError): validate_career(data)

    def test_no_private_contact_details(self):
        """The owner's email and office address stay out of the site, also from the CV."""
        for page in ('about','about/cv'):
            text=main_of(page); self.assertIsNone(re.search(EMAIL,text)); self.assertNotRegex(text,r'(?i)\broom \d|\b75\d{3}\b')
        self.assertIsNone(re.search(EMAIL,(ROOT/'data/career.json').read_text(encoding='utf-8')))

    def test_about(self):
        text=main_of('about'); self.assertEqual(text.count('<h1'),1)
        levels=[int(n) for n in re.findall(r'<h(\d)',text)]
        self.assertTrue(all(b<=a+1 for a,b in zip(levels,levels[1:])),levels)
        for r in self.data['positions']: self.assertEqual(html.escape(f'{r["organization"]}, {r["place"]}') in text.split('id="positions"')[1].split('</section>')[0],any(p['kind']!='early' and p['organization']==r['organization'] for p in self.data['positions']))
        for href in ('href="cv/"','https://orcid.org/0000-0002-9644-8330','https://scholar.google.com/citations?user='): self.assertIn(href,text)

    def test_cv_is_complete(self):
        text=html.unescape(main_of('about/cv')); content=build.load_content(build.load()[0]); page=build.render('about/cv')
        rows=[*(r['title'] for r in all_papers(content,load_papers(content))),*(r['title'] for r in json.loads(build.read('data/talks.json'))),*(r['title'] for r in json.loads(build.read('data/grants.json'))),
              *(r['name'] for r in json.loads(build.read('data/students.json'))),*(r['organization'] for r in self.data['positions']),*(r['dissertation'] for r in self.data['education'] if 'dissertation' in r),
              *(g for r in self.data['collaborations'] for g in r['groups']),*(g for r in self.data['service'] for x in r['roles'] for g in x['groups']),*self.data['reviewing']['journals'],*self.data['reviewing']['programs'],*self.data['interests']]
        for row in rows: self.assertIn(row,text)
        for c in content['courses']: self.assertEqual(f'({c["code"]})' in text,c['status']=='taught',c['id'])
        self.assertIn('<title>Curriculum vitae |',page); self.assertIn('href="../../about/" aria-current="page"',page)
        self.assertNotRegex(re.sub('<[^>]+>','',text),r'[.?!]\.\s')
        # Without scripting the button does nothing, so it stays hidden.
        self.assertRegex(page,r'<button[^>]* data-print hidden>')

if __name__=='__main__': unittest.main()
