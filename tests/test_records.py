import copy, json, re, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from scripts import build
from scripts.papers import all_papers, load_papers
from scripts.records import RECORD_PAGES, load_records, validate_records

class RecordTests(unittest.TestCase):
    def setUp(self):
        self.papers=json.loads((ROOT/'data/publications.json').read_text(encoding='utf-8'))
        self.data=copy.deepcopy(load_records(self.papers))
    def rejects(self, group, **change):
        """One changed record must stop the build."""
        data=copy.deepcopy(self.data); row=next(r for r in data[group] if r.get('level')!='undergraduate')
        row.update(change)
        with self.subTest(group=group,change=change),self.assertRaises(ValueError): validate_records(data,self.papers)

    def test_invalid_records_stop_the_build(self):
        for change in (dict(name=''),dict(name='person@example.edu'),dict(level='postdoc'),dict(start='2025-13'),dict(start='2025'),
                       dict(start='2030-01',end='2025-01'),dict(phd='2025'),dict(id='Not An ID'),dict(papers=[]),dict(papers=['missing-study']),
                       dict(papers=['quarles-2017-trappist-1']),dict(papers=[dict(title='Paper',year=2020,bibcode='not a bibcode')]),
                       dict(papers=[dict(title=self.papers[0]['title'],year=2026,bibcode='2020AJ....159..260R')])):
            self.rejects('students',**change)
        for change in (dict(kind='poster'),dict(title=' '),dict(date='June 2020'),dict(coauthors=[]),dict(youtube_id='https://youtu.be/x')): self.rejects('talks',**change)
        for change in (dict(role='principal'),dict(years='academic'),dict(start=2030,end=2020),dict(amount='$5'),dict(amount=0),dict(student_support=False)): self.rejects('grants',**change)
        undergraduate=copy.deepcopy(self.data); next(r for r in undergraduate['students'] if r['level']=='undergraduate')['phd']=2020
        swapped=copy.deepcopy(self.data); swapped['talks'].reverse()
        repeated=copy.deepcopy(self.data); repeated['grants'].append(repeated['grants'][0])
        for data in (undergraduate,swapped,repeated,dict(self.data,extra=[])):
            with self.assertRaises(ValueError): validate_records(data,self.papers)

    def test_contact_details_have_no_place(self):
        """A student record holds only what the student agreed to: no address, photograph or grade fits."""
        for field in ('email','phone','photo','website','gpa'): self.rejects('students',**{field:'x'})
        for name in RECORD_PAGES:
            main=build.render('research/'+name).split('<main')[1].split('</main>')[0]
            self.assertIsNone(re.search(r'[\w.+-]+@[\w-]+\.[\w.]+|mailto:',main))

    def test_every_record_is_on_its_page(self):
        import html
        for name,titles in (('students',[r['name'] for r in self.data['students']]),('talks',[r['title'] for r in self.data['talks']]),('grants',[r['title'] for r in self.data['grants']])):
            page=build.render('research/'+name); main=page.split('<main')[1].split('</main>')[0]
            self.assertCountEqual([html.unescape(t) for t in re.findall(r'<li[^>]*><p class="record-date">.*?<h3>(.*?)</h3>',main)],titles)
            self.assertEqual(page.count('<h1>'),1)
            self.assertIn(f'href="../{name}/" aria-current="page"',main)
            self.assertIn('href="../../research/" aria-current="page"',page)
            self.assertIn(f'<title>{RECORD_PAGES[name][0]} |',page)
            self.assertIn(RECORD_PAGES[name][1],page)

    def test_students_are_grouped_and_linked(self):
        content=build.load_content(build.load()[0]); listed={r['bibcode']:r for r in all_papers(content,load_papers(content)) if 'bibcode' in r}
        page=build.render('research/students')
        current=page.split('id="current"')[1].split('</section>')[0]
        self.assertEqual(current.count('– present'),sum(r['end'] is None for r in self.data['students'])); self.assertEqual(page.count('– present'),current.count('– present'))
        for r in self.data['students']:
            for paper in r.get('papers',[]):
                if isinstance(paper,str): self.assertRegex(page,rf'href="../../research/[a-z-]+/#paper-{paper}"')
                else:
                    # The title opens arXiv, or the journal when there is no arXiv version.
                    row=listed[paper['bibcode']]; target='https://arxiv.org/abs/'+row['arxiv'] if 'arxiv' in row else 'https://doi.org/'+row['doi']
                    self.assertRegex(page,rf'href="{re.escape(target)}"[^>]*>{re.escape(build.esc(paper["title"]))}')

    def test_recordings_wait_for_the_reader(self):
        """No player is live in the page; the link reaches YouTube without scripting."""
        page=build.render('research/talks'); recorded=[r for r in self.data['talks'] if 'youtube_id' in r]
        self.assertEqual(page.count('data-media-open="video"'),len(recorded))
        self.assertNotIn('<iframe',re.sub(r'<template.*?</template>','',page,flags=re.S)); self.assertNotIn('autoplay',page)
        for r in recorded:
            self.assertIn(f'href="https://www.youtube.com/watch?v={r["youtube_id"]}" data-media-open="video"',page)
            self.assertIn(f'src="https://www.youtube.com/embed/{r["youtube_id"]}?rel=0"',page)

    def test_grants_state_role_and_amount(self):
        page=build.render('research/grants')
        for r in self.data['grants']:
            if 'amount' in r: self.assertIn(f'Co-Investigator · ${r["amount"]:,}',page)
        self.assertEqual(page.count('Fiscal years'),sum(r['years']=='fiscal' for r in self.data['grants']))

    def test_research_links_to_all_three(self):
        section=build.render('research').split('id="research-opportunities"')[1].split('</section>')[0]
        self.assertEqual(re.findall(r'<li><img src="../assets/images/tile-record-[a-z]+.webp"[^>]*><div><a href="([a-z]+)/">',section),list(RECORD_PAGES))

    def test_terminology(self):
        text=json.dumps({k:self.data[k] for k in ('grants','students')},ensure_ascii=False)+' '.join(' '.join(v) for v in RECORD_PAGES.values())
        self.assertIsNone(re.search(r'\b(?:solar system|Solar system|[Mm]oon-(?:mass|sized?))\b',text))
if __name__=='__main__': unittest.main()
