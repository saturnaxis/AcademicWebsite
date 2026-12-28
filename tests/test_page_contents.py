import html, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PageContentsTests(unittest.TestCase):
    """"On this page" on Teaching, Publications and About leads to every section, in order."""

    def page(self, name):
        source = (ROOT / '_site' / name / 'index.html').read_text(encoding='utf-8')
        nav = re.search(r'<nav id="page-links" aria-label="([^"]+)"[^>]*>(.*?)</nav>', source, re.S)
        links = re.findall(r'<a href="#([^"]+)"(?: data-place="[^"]+")?( hidden)?>(.*?)</a>', nav[2])
        self.assertTrue(links)
        places = []
        for target, _, title in links:
            self.assertEqual(source.count(f'id="{target}"'), 1, target)
            self.assertTrue(title.strip())
            places.append(source.index(f'id="{target}"'))
        self.assertEqual(places, sorted(places))
        self.assertEqual(source.count('id="contents-toggle"'), 1)
        self.assertIn('aria-controls="page-links"', source)
        return nav[1], [(target, bool(hidden), html.unescape(title)) for target, hidden, title in links], source

    def test_teaching(self):
        label, links, source = self.page('teaching')
        self.assertEqual(label, 'Teaching sections')
        self.assertEqual(links[0], ('teaching-featured-title', False, 'Featured projects'))
        self.assertEqual([target for target, _, _ in links[1:]], re.findall(r'id="(institution-[^"]+)"', source))

    def test_publications(self):
        label, links, source = self.page('publications')
        self.assertEqual(label, 'Publications sections')
        # The search needs JavaScript, so its link stays hidden until the script runs.
        self.assertEqual(links[:2], [('paper-search', True, 'Search papers'), ('books', False, 'Book')])
        self.assertEqual([target for target, _, _ in links[2:]], re.findall(r'id="(year-\d{4})"', source))
        self.assertFalse(any(hidden for _, hidden, _ in links[2:]))
        # The menu button of phones shows these words instead of a bare year.
        for year in re.findall(r'id="year-(\d{4})"', source): self.assertIn(f'<a href="#year-{year}" data-place="Papers from {year}">{year}</a>', source)
        self.assertIn('data-place="Paper search"', source)

    def test_about(self):
        label, links, _ = self.page('about')
        self.assertEqual(label, 'About sections')
        self.assertEqual([title for _, _, title in links], ['Biography', 'Positions', 'Honors', 'Research collaborations', 'Service', 'Reviewing', 'In the media'])
        self.assertFalse(any(hidden for _, hidden, _ in links))


if __name__ == '__main__':
    unittest.main()
