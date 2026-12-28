"""The monthly check of links to other websites, with stand-ins for those websites."""
import io
import json
import socket
import sys
import unittest
import urllib.error
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import check_links as links


def answers(result):
    def fetch(address):
        if isinstance(result, Exception): raise result
        return result if isinstance(result, tuple) else (address, result)
    return fetch


def refused(code): return urllib.error.HTTPError('https://example.org/', code, '', {}, io.BytesIO())


class LinkTests(unittest.TestCase):
    def test_collect(self):
        with TemporaryDirectory() as tmp:
            site = Path(tmp); (site/'about').mkdir(); own = links.load_site()['address']
            (site/'index.html').write_text(f'<a href="https://example.org/a?x=1&amp;y=2#part">1</a><a class="b" href="{own}games/">2</a><link href="https://example.org/no"><a href="about/">3</a>')
            (site/'about/index.html').write_text('<a href="https://example.org/a?x=1&amp;y=2">1</a><iframe title="t" src="https://example.org/frame"></iframe><a href="https://scixplorer.org/abs/1/abstract">4</a>')
            self.assertEqual(links.collect(site), {'https://example.org/a?x=1&y=2': ['.', 'about'], 'https://example.org/frame': ['about']})

    def test_visit(self):
        article = 'https://example.org/space/moons-of-binary-stars'
        gone = urllib.error.URLError(socket.gaierror())
        for address, result, state in (
                (article, b'', links.WORKS), (article, refused(404), links.BROKEN), (article, refused(410), links.BROKEN), (article, gone, links.BROKEN),
                (article, refused(403), links.UNSURE), (article, refused(500), links.UNSURE), (article, TimeoutError(), links.UNSURE),
                (article, ('https://example.org/2020/moons-of-binary-stars/', b''), links.WORKS), (article, ('https://other.example/news', b''), links.UNSURE),
                ('https://example.org/', ('https://example.org/welcome', b''), links.WORKS),
                ('https://doi.org/10.1/x', json.dumps({'responseCode': 1}).encode(), links.WORKS), ('https://doi.org/10.1/x', json.dumps({'responseCode': 100}).encode(), links.BROKEN),
                ('https://doi.org/10.1/x', b'<html>', links.UNSURE),
                ('https://www.youtube.com/watch?v=abcdefghijk', b'{}', links.WORKS), ('https://www.youtube.com/watch?v=abcdefghijk', refused(400), links.BROKEN),
                ('https://www.youtube.com/watch?v=abcdefghijk', refused(401), links.UNSURE)):
            with self.subTest(address=address, result=result): self.assertEqual(links.visit(address, answers(result))[0], state)

    def test_arxiv(self):
        feed = b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2001.00001v3</id></entry></feed>'
        known, unknown = 'https://arxiv.org/abs/2001.00001', 'https://arxiv.org/abs/2001.00002'
        self.assertEqual({a: s for a, (s, _) in links.check([known, unknown], answers(feed)).items()}, {known: links.WORKS, unknown: links.BROKEN})
        self.assertEqual(links.check([known], answers(refused(503)))[known][0], links.UNSURE)

    def test_report_and_exit(self):
        site = {'https://a.example/x|y': ['.'], 'https://b.example/': ['about'], 'https://c.example/': ['games']}
        results = dict(zip(site, ((links.BROKEN, 'answer 404'), (links.UNSURE, 'answer 403'), (links.WORKS, ''))))
        words = links.report(site, results)
        self.assertIn('1 of 3 links work.', words); self.assertIn('| https://a.example/x%7Cy | answer 404 | home |', words)
        self.assertLess(words.index('## Broken'), words.index('## Please open these yourself')); self.assertNotIn('c.example', words)
        with TemporaryDirectory() as tmp:
            file = Path(tmp)/'summary.md'
            for found, code in ((results, 1), ({**results, 'https://a.example/x|y': (links.UNSURE, '')}, 0)):  # Only a broken link fails.
                with patch.object(links, 'collect', return_value=site), patch.object(links, 'check', return_value=found), patch('builtins.print'), patch.object(sys, 'argv', ['check_links.py', '--report', str(file)]):
                    self.assertEqual(links.main(), code)
            self.assertEqual(file.read_text().count('# Links to other websites'), 2)
        with patch.object(links, 'collect', return_value={}), patch.object(sys, 'argv', ['check_links.py']), self.assertRaises(SystemExit): links.main()

    def test_apart_from_deployment(self):
        """A website elsewhere never stops an update of this one, and the check can change nothing."""
        workflows = ROOT/'.github/workflows'
        self.assertNotIn('check_links', (workflows/'pages.yml').read_text())
        text = (workflows/'links.yml').read_text()
        self.assertIn('permissions:\n  contents: read\n', text)
        for word in ('secrets.', 'write', 'push:'): self.assertNotIn(word, text.replace('GitHub writes', ''))


if __name__ == '__main__': unittest.main()
