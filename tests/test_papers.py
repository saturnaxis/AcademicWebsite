import copy, json, sys, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from scripts import build
from scripts.papers import all_papers, authors_line, constellation, listed_row, load_papers, load_scholar, source_line, validate_papers, validate_scholar

class PaperTests(unittest.TestCase):
    def setUp(self):
        self.content=build.load_content(build.load()[0]); self.papers=load_papers(self.content)
        self.topics=[t['id'] for t in self.content['research']]
    def validate(self, papers): return validate_papers(papers,self.content['publications'],self.topics)

    def test_invalid_papers_stop_the_build(self):
        study=self.content['publications'][0]
        for change in (dict(id='Not An ID'),dict(id=study['id']),dict(id=self.papers[1]['id']),dict(title=study['title'].upper()),dict(kind='talk'),dict(year='2026'),dict(month=13),
                       dict(authors=[]),dict(authors=['person@example.edu']),dict(authors=['A. Someone']),dict(more_authors=False),dict(volume='12'),dict(page='pp. 3'),
                       dict(doi='https://doi.org/10.1/x'),dict(doi=study['links']['publication'].removeprefix('https://doi.org/')),dict(arxiv='astro'),dict(bibcode='short'),
                       dict(themes=['unknown']),dict(themes=[]),dict(themes=['exomoons','exomoons']),dict(citations=5)):
            papers=copy.deepcopy(self.papers); next(p for p in papers if p['id']=='patel-2025-k2-18b-moons').update(change)
            with self.subTest(change=change),self.assertRaises(ValueError): self.validate(papers)
        for kind,field in (('article','doi'),('preprint','arxiv')):
            papers=copy.deepcopy(self.papers); del next(p for p in papers if p['kind']==kind)[field]
            with self.subTest(kind=kind),self.assertRaises(ValueError): self.validate(papers)

    def test_complete_list_newest_first(self):
        rows=all_papers(self.content,self.papers)
        self.assertEqual(len(rows),len(self.content['publications'])+len(self.papers)-1)  # The book has its own place.
        self.assertEqual([r['year'] for r in rows],sorted((r['year'] for r in rows),reverse=True))
        for field in ('id','title'): self.assertEqual(len({r[field] for r in rows}),len(rows))
        page=build.render('publications')
        for r in rows: self.assertEqual(page.count(f'<li id="paper-{r["id"]}"'),1)
        for p in self.content['publications']: self.assertRegex(page,rf'href="\.\./research/[a-z-]+/#paper-{p["id"]}"')
        self.assertIn('https://orcid.org/0000-0002-9644-8330',page)
        self.assertNotRegex(page.split('<main')[1].split('</main>')[0],r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|mailto:')

    def test_owner_topics(self):
        """Chosen by the owner on 2026-12-25."""
        found={p['id']:p['themes'] for p in self.papers}
        for ident in ('quarles-2011-instability-transition','quarles-2012-resonances','musielak-2014-three-body-problem'): self.assertIn('circumstellar-planets',found[ident])
        discoveries=('kostov-2021-tic-172900988','kostov-2020-single-conjunction','kostov-2020-toi-1338','socia-2020-kepler-1661b','orosz-2019-kepler-47','kostov-2016-kepler-1647b','welsh-2015-kepler-453b')
        for ident in discoveries: self.assertLessEqual({'circumbinary-planets','exoplanet-observations'},set(found[ident]))
        self.assertEqual(sum('exoplanet-observations' in themes for themes in found.values()),14)
        self.assertIn('<option value="exoplanet-observations">Exoplanet observations</option>',build.render('publications'))

    def test_paper_buttons(self):
        """The owner asked on 2026-12-25 for an arXiv button on every paper and one name, Journal, for the published version."""
        rows=all_papers(self.content,self.papers)
        self.assertEqual([r['id'] for r in rows if 'arxiv' not in r],['sanghi-2025-alpha-centauri-miri'])  # No arXiv version was found.
        numbers=[r['arxiv'] for r in rows if 'arxiv' in r]; self.assertEqual(len(set(numbers)),len(numbers))
        page=build.render('publications')
        for number in numbers: self.assertIn(f'href="https://arxiv.org/abs/{number}"',page)
        self.assertEqual(page.count('>Journal<'),sum('doi' in r for r in rows)+1)  # And the book.
        self.assertNotIn('Publisher',page.split('<main')[1].split('</main>')[0])

    def test_constellation_choice(self):
        """Most cited, most interesting and newest; a paper with two places keeps both and the next in line fills the free one."""
        row=lambda i,cited: dict(id=i,themes=['a'],cited=cited); content={'research':[{'id':'a'},{'id':'b','children':['a']}]}
        def choose(favorite,*rows):
            with patch('scripts.papers.saved_entry',side_effect=lambda r: {} if r['cited'] is None else {'citations':r['cited']}):
                return {r['id']:' · '.join(reasons) for r,reasons in constellation(content,[row(i,n) for i,n in rows],{'a':favorite})['a']}
        five=(('new',0),('second',3),('fav',5),('top',9),('next',7))
        self.assertEqual(choose('fav',*five),{'top':'Most cited','fav':'Most interesting','new':'Newest'})
        self.assertEqual(choose('top',*five),{'top':'Most cited · Most interesting','next':'Highly cited','new':'Newest'})
        self.assertEqual(choose('new',*five),{'top':'Most cited','new':'Most interesting · Newest','second':'Recent'})
        self.assertEqual(choose('new',('new',9),('second',3),('old',5)),{'new':'Most cited · Most interesting · Newest','old':'Highly cited','second':'Recent'})
        self.assertEqual(choose('b',('a1',4),('b',4)),{'a1':'Most cited · Newest','b':'Most interesting'})  # Equal counts: the newer one.
        self.assertEqual(choose('fav',('new',None),('fav',None),('old',None)),{'fav':'Most interesting','new':'Newest'})
        for favorites in ({},{'a':'missing'},{'a':'new','b':'new'},[]):
            with self.subTest(favorites=favorites),self.assertRaises(ValueError): constellation(content,[dict(id='new',themes=['a'],doi='10.1/x')],favorites)

    def test_google_scholar_numbers(self):
        found=load_scholar(); self.assertEqual(validate_scholar(dict(found)),found)
        for change in (dict(retrieved='12/25/2026'),dict(retrieved='2026-13-01'),dict(retrieved=None),dict(citations='4,074'),dict(citations=0),dict(h=True),dict(h=65),dict(i10=46),dict(source='other')):
            with self.subTest(change=change),self.assertRaises(ValueError): validate_scholar(found|change)
        for page in ('publications','about/cv'):
            text=build.render(page); self.assertIn(f'<span>Google Scholar</span> <span><strong>{found["citations"]:,}</strong> citations · h-index <strong>{found["h"]}</strong>',text); self.assertIn('Last updated in ',text)

    def test_metrics_and_cite(self):
        """One line with the paper count, and SciX's counts once it has been read. No count stands beside a paper."""
        works=len(self.content['publications'])+len(self.papers); total=works-1
        with patch('scripts.papers.metrics',return_value=None): page=build.render('publications')
        self.assertIn(f'<p class="paper-metrics"><strong>{total}</strong> papers and book chapters</p><ul class="paper-counts"><li><span>Google Scholar</span>',page); self.assertNotIn('SciX focuses',page); self.assertNotIn('<span>SciX</span>',page)
        for counted,scope in ((works,''),(works-2,f'The SciX numbers cover {works-2} of the {works} publications listed here.')):
            with patch('scripts.papers.metrics',return_value=dict(retrieved='2027-01-01',citations=1234,h=22,counted=counted,works=works)): page=build.render('publications')
            self.assertIn('<li><span>SciX</span> <span><strong>1,234</strong> citations · h-index <strong>22</strong></span></li><li><span>Google Scholar</span>',page); self.assertEqual('The SciX numbers cover' in page,bool(scope)); self.assertIn(scope,page)
            self.assertIn('so it finds more citations. ',page); self.assertIn('An h-index of 22 means that 22 publications have each been cited at least 22 times. Last updated in January 2027 (SciX) and ',page)
        rows=all_papers(self.content,self.papers); cited=sum(bool(r.get('cite',{}).get('bibtex')) for r in rows)
        self.assertGreaterEqual(cited,len(self.content['publications'])); books=sum('cite' in listed_row(p) for p in self.papers if p['kind']=='book')
        self.assertEqual(page.count('<template data-media="citation"'),cited+books)

    def test_corrected_records(self):
        """Links that the source list had wrong; checked on 2026-12-25 against Crossref and OpenAlex."""
        found={p['id']:p for p in self.papers}
        for ident,doi in {'rowe-2015-planetary-candidates-v':'10.1088/0067-0049/217/1/16','mullally-2015-planetary-candidates-vi':'10.1088/0067-0049/217/2/31',
                          'beichman-2026-hd-80606b':'10.3847/1538-3881/ae9a8c','patel-2025-k2-18b-moons':'10.1093/mnrasl/slaf077'}.items(): self.assertEqual(found[ident]['doi'],doi)
        for ident in ('beichman-2026-hd-80606b','patel-2025-k2-18b-moons'): self.assertNotIn('bibcode',found[ident])  # SciX supplies the final ones.
        self.assertEqual((found['martin-2020-alpha-centauri-b-disc']['volume'],found['kostov-2020-toi-1338']['volume']),(496,159))

    def test_authors_and_sources(self):
        row=dict(authors=['A. One','El Two, B.','C. D. Three','B. Quarles'],kind='article',venue='A & B',volume=3,page='5-9')
        self.assertEqual(authors_line(row).replace('\N{NO-BREAK SPACE}',' '),'One, A., El Two, B., Three, C. D., <strong>Quarles, B.</strong>')
        self.assertEqual(source_line(row),'A &amp; B 3, 5')
        short=authors_line(dict(row,authors=['A. One'],more_authors=True)).replace('\N{NO-BREAK SPACE}',' ')
        self.assertEqual(short,'One, A., et al., including <strong>Quarles, B.</strong>')
        self.assertEqual(source_line(dict(row,kind='preprint',arxiv='2609.32893')),'arXiv preprint 2609.32893')
if __name__=='__main__': unittest.main()
