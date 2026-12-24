import copy, json, unittest
from scripts.citation import aastex, bibcode, bibtex, latex, validate_citation
from scripts.content import ROOT, load

RECORDS = {r['id']: r for r in json.loads((ROOT/'data/publications.json').read_text())}
# Checked against the journals' Crossref records on December 23, 2026.
BIBCODES = {
    'briseno-2026-moon-packing': '2026ApJ..1007..136B', 'patel-2026-tidally-torn': '2026AJ....171...11P',
    'wagner-2025-astrometry': '2025ApJ...991L..44W', 'beichman-2025-worlds-next-door': '2025ApJ...989L..22B',
    'kipping-2022-exomoon-survey': '2022NatAs...6..367K', 'quarles-2019-early-solar-system': '2019AJ....157...67Q',
    'quarles-2019-obliquity-binaries': '2019ApJ...886...56Q', 'quarles-2018-circumbinary-stability': '2018ApJ...856..150Q',
    'quarles-2017-trappist-1': '2017ApJ...842L...5Q', 'quarles-2016-alpha-centauri': '2016AJ....151..111Q',
    'satyal-2022-moon-packing': '2022MNRAS.516...39S', 'quarles-2021-exomoons-alpha-centauri': '2021AJ....162...58Q',
    'quarles-2020-circumstellar-stability': '2020AJ....159...80Q', 'hong-2019-kepler-1647': '2019AJ....158....8H',
    'quarles-2018-planet-packing': '2018AJ....155..130Q', 'quarles-2018-forced-eccentricity': '2018AJ....155...64Q',
    'barnes-2016-early-venus': '2016AsBio..16..487B',
}

class CitationTests(unittest.TestCase):
    def test_reviewed_studies_keep_stored_values(self):
        self.assertEqual({k: bibcode(r) for k, r in RECORDS.items() if k in BIBCODES}, BIBCODES)
        self.assertEqual(len({RECORDS[k]['arxiv'] for k in BIBCODES}), len(BIBCODES))

    def test_bibtex(self):
        entry = bibtex(RECORDS['briseno-2026-moon-packing'])
        for value in ('@ARTICLE{2026ApJ..1007..136B,', r'author = {{Brise{\~n}o}, Alan and {Quarles}, Billy and {Rosario-Franco}, Marialis}',
                      'journal = {\\apj}', 'year = 2026', 'month = aug', 'volume = {1007}', 'number = {2}', 'eid = {136}', 'pages = {136}',
                      'doi = {10.3847/1538-4357/ae8c33}', 'eprint = {2607.14323}', 'primaryClass = {astro-ph.EP}'):
            self.assertIn(value, entry)
        for record in (RECORDS[k] for k in BIBCODES):
            entry = bibtex(record)
            self.assertTrue(entry.isascii())
            self.assertEqual(entry.count('{'), entry.count('}'))
            self.assertEqual(' '.join(entry.split('title =')[0].split()).count(' and '), len(record['authors'])-1)
        self.assertNotIn('eid', bibtex(RECORDS['kipping-2022-exomoon-survey']))  # A page range, not an article number.

    def test_aastex_author_rule(self):
        for ident, expected in (
            ('quarles-2016-alpha-centauri', r'\bibitem[Quarles \& Lissauer(2016)]{2016AJ....151..111Q} Quarles, B. \& Lissauer, J.~J.\ 2016, \aj, 151, 5, 111. doi:10.3847/0004-6256/151/5/111'),
            ('patel-2026-tidally-torn', r'\bibitem[Patel et al.(2026)]{2026AJ....171...11P} Patel, S.~D., Quarles, B., Weinberg, N.~N., et al.\ 2026, \aj, 171, 1, 11. doi:10.3847/1538-3881/ae1b8c'),
            ('quarles-2019-obliquity-binaries', r'\bibitem[Quarles et al.(2019)]{2019ApJ...886...56Q} Quarles, B., Li, G., \& Lissauer, J.~J.\ 2019, \apj, 886, 1, 56. doi:10.3847/1538-4357/ab46b5'),
            ('beichman-2025-worlds-next-door', r'\bibitem[Beichman et al.(2025)]{2025ApJ...989L..22B} Beichman, C., Sanghi, A., Mawet, D., et al.\ 2025, \apjl, 989, 2, L22. doi:10.3847/2041-8213/adf53f')):
            self.assertEqual(aastex(RECORDS[ident]), expected)

    def test_unmapped_text_stops_the_build(self):
        self.assertEqual(latex('Szulágyi & α'), r"Szul{\'a}gyi \& {\ensuremath{\alpha}}")
        for value in ('β Pictoris', 'a{b', 'a"b', 'tab\t'):
            with self.subTest(value=value), self.assertRaises(ValueError): latex(value)

    def test_validation(self):
        record = RECORDS['wagner-2025-astrometry']
        validate_citation(record['citation'], record)
        for key, value in (('volume', '991'), ('volume', True), ('number', 0), ('month', 'October'), ('page', '44'), ('page', 44), ('extra', 1),
                           ('corrects', []), ('corrects', ['title']), ('corrects', ['number', 'month']), ('corrects', 'author')):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                validate_citation(dict(record['citation'], **{key: value}), record)
        with self.assertRaises(ValueError): validate_citation(None, record)
        with self.assertRaises(ValueError): validate_citation(record['citation'], dict(record, type='Unknown Journal'))

if __name__ == '__main__':
    unittest.main()
