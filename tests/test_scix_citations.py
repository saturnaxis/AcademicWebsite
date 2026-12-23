"""SciX retrieval against a local stand-in server. No test contacts SciX."""
import copy
import io
import json
import os
import re
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from scripts import scix_citations as sc
from scripts.citation import aastex, bibcode, bibtex, check_entry, citation_details, doi

ROOT = Path(__file__).resolve().parents[1]
TOKEN = 'private-test-marker-0123456789'
RECORDS = json.loads((ROOT/'data/publications.json').read_text())
# Entries for the ten studies, written by the formatter code that SciX publishes.
EXPORT = json.loads((ROOT/'tests/scix_export.json').read_text())
DOCS = [{'bibcode': bibcode(r), 'doi': [doi(r).upper()], 'identifier': ['arXiv:'+r['arxiv'], doi(r), bibcode(r)]} for r in RECORDS]

class StandIn:
    """Answers like SciX; each test may replace one answer."""
    def __init__(self, docs=DOCS, bibtex=EXPORT['bibtex'], aastex=EXPORT['aastex'], failures=()):
        self.docs, self.exports, self.failures, self.requests = docs, {'bibtex': bibtex, 'aastex': aastex}, list(failures), []
        outer = self
        class Handler(BaseHTTPRequestHandler):
            def reply(self):
                body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
                outer.requests.append((self.command, self.path, dict(self.headers), body))
                if outer.failures:
                    status, headers, content = outer.failures.pop(0)
                else:
                    status, headers, content = 200, {}, outer.answer(self.path, body)
                content = content if isinstance(content, bytes) else json.dumps(content).encode()
                self.send_response(status)
                for key, value in headers.items(): self.send_header(key, value)
                self.send_header('Content-Length', str(len(content))); self.end_headers(); self.wfile.write(content)
            do_GET = do_POST = reply
            def log_message(self, *args): pass
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.base = f'http://127.0.0.1:{self.server.server_port}/v1/'

    def answer(self, path, body):
        if path.startswith('/v1/search/query?'):
            wanted = set(re.findall(r'"([^"]+)"', parse_qs(urlsplit(path).query)['q'][0]))
            docs = [d for d in self.docs if wanted & {v.lower() for v in d['doi']}]
            return {'response': {'numFound': len(docs), 'start': 0, 'docs': docs}}
        return {'msg': 'Retrieved abstracts', 'export': self.exports[path.rsplit('/', 1)[1]]}

    def __enter__(self):
        threading.Thread(target=self.server.serve_forever, args=(.01,), daemon=True).start(); return self
    def __exit__(self, *args):
        self.server.shutdown(); self.server.server_close()

class SciXCitationTests(unittest.TestCase):
    def setUp(self):
        """A deployment runs these tests with its own SciX file in place; each test starts without one."""
        environment = patch.dict(os.environ); environment.start(); self.addCleanup(environment.stop)
        os.environ.pop('SCIX_CITATIONS', None)

    def run_step(self, server=None, token=TOKEN):
        """The deployment step as the workflow runs it."""
        self.waits = []
        with tempfile.TemporaryDirectory() as folder:
            output, env, summary = (Path(folder)/n for n in ('citations.json', 'env', 'summary'))
            environ = {'GITHUB_ENV': str(env), 'GITHUB_STEP_SUMMARY': str(summary)} | ({'SCIX_API_TOKEN': token} if token is not None else {})
            connect = lambda value: sc.Client(value, base=server.base if server else 'http://127.0.0.1:9/', sleep=self.waits.append)
            with redirect_stdout(io.StringIO()) as printed: self.assertEqual(sc.main(output, environ, connect), 0)
            written = [p.read_text() if p.exists() else '' for p in (output, env, summary)]
        self.printed = printed.getvalue()
        for text in (*written, self.printed): self.assertNotIn(TOKEN, text)
        self.assertEqual(bool(written[0]), 'SCIX_CITATIONS=' in written[1])
        return json.loads(written[0])['entries'] if written[0] else {}

    def test_every_study_comes_from_scix(self):
        with StandIn() as server: entries = self.run_step(server)
        self.assertEqual(set(entries), {doi(r) for r in RECORDS})
        for r in RECORDS:
            entry = entries[doi(r)]
            self.assertEqual((entry['arxiv'], entry['bibcode']), (r['arxiv'], bibcode(r)))
            self.assertIn('adsnote', entry['bibtex']); self.assertTrue(entry['aastex'].startswith('\\bibitem['))
        self.assertIn('Citations from SciX: 10 of 10', self.printed); self.assertNotIn('::warning::', self.printed)
        self.assertEqual([(m, urlsplit(p).path) for m, p, _, _ in server.requests],
                         [('GET', '/v1/search/query'), ('POST', '/v1/export/bibtex'), ('POST', '/v1/export/aastex')])
        for _, path, headers, body in server.requests:
            self.assertEqual(headers['Authorization'], 'Bearer '+TOKEN)
            self.assertNotIn(TOKEN, path+body.decode())

    def test_stored_entries_match_the_scix_format(self):
        """The backup differs from SciX only in line breaks, one apostrophe form and the ADS note."""
        scix = {kind: sc.split_entries(EXPORT[kind], start) for kind, start in (('bibtex', r'(?m:^@[A-Za-z]+\{)'), ('aastex', r'\\bibitem\['))}
        plain = lambda text: ' '.join(text.replace(r'{\textquoteright}', "'").split())
        for r in RECORDS:
            with self.subTest(r['id']):
                self.assertEqual(aastex(r), scix['aastex'][bibcode(r)])
                official = re.sub(r',\n\s*adsnote = [^\n]*', '', scix['bibtex'][bibcode(r)])
                self.assertEqual(plain(bibtex(r)), plain(official))

    def test_no_token_uses_stored_values(self):
        for token in (None, '', 'short', 'has a space and\nnewline in it'):
            with self.subTest(token=token):
                self.assertEqual(self.run_step(token=token), {}); self.assertIn('SciX was not used', self.printed)

    def test_failures_use_stored_values(self):
        busy = (503, {}, {})
        for failures, count, wait in (([(401, {}, {'token': TOKEN})], 1, []), ([(400, {}, {})], 1, []), ([busy, busy], 2, [2]),
                                      ([(429, {'Retry-After': '7'}, {}), busy], 2, [7]), ([(429, {'Retry-After': '3600'}, {})], 1, []),
                                      ([(200, {}, b'<html>')], 1, []), ([(200, {}, [])], 1, []), ([(200, {}, {'response': None})], 1, []),
                                      ([(200, {}, b'x'*(sc.MAX_BYTES+1))], 1, [])):
            with self.subTest(failures=str(failures)[:80]), StandIn(failures=failures) as server:
                self.assertEqual(self.run_step(server), {}); self.assertEqual((len(server.requests), self.waits), (count, wait))
                self.assertIn('::warning::SciX was not used', self.printed)
        self.assertEqual(self.run_step(), {}); self.assertIn('could not be reached', self.printed)

    def test_one_busy_answer_recovers(self):
        with StandIn(failures=[(503, {'Retry-After': '1'}, {})]) as server: self.assertEqual(len(self.run_step(server)), 10)
        self.assertEqual(self.waits, [1])

    def test_time_budget(self):
        clock = iter([0, sc.BUDGET+1])
        with StandIn() as server, self.assertRaisesRegex(sc.SyncError, 'too long'):
            sc.Client(TOKEN, base=server.base, clock=lambda: next(clock)).request('search/query?q=x')
        self.assertEqual(server.requests, [])

    def test_token_never_follows_a_redirect(self):
        with StandIn() as other, StandIn(failures=[(302, {'Location': other.base+'elsewhere'}, {})]) as server:
            self.assertEqual(self.run_step(server), {}); self.assertEqual(other.requests, [])

    def test_a_doubtful_answer_keeps_only_that_study_stored(self):
        def changed(**fields): return [dict(DOCS[0], **fields)]+DOCS[1:]
        first = RECORDS[0]
        cases = {'not found': dict(docs=DOCS[1:]), 'more than one': dict(docs=DOCS+[dict(DOCS[0], bibcode='2026arXiv260714323B')]),
                 'identifier differs': dict(docs=changed(bibcode='2026ApJ..1007..137B')), 'arXiv number differs': dict(docs=changed(identifier=['arXiv:2607.99999'])),
                 'did not pass': dict(bibtex=EXPORT['bibtex'].replace(doi(first), '10.1/other'))}
        for reason, answer in cases.items():
            with self.subTest(reason), StandIn(**answer) as server:
                entries = self.run_step(server)
                self.assertNotIn(doi(first), entries); self.assertEqual(len(entries), 9); self.assertIn(reason, self.printed)
        with StandIn(docs=changed(identifier=[])) as server: self.assertIsNone(self.run_step(server)[doi(first)]['arxiv'])

    def test_batches(self):
        with patch.object(sc, 'BATCH', 4), StandIn() as server: self.assertEqual(len(self.run_step(server)), 10)
        self.assertEqual(len(server.requests), 9)

    def test_entry_checks(self):
        with StandIn() as server: entries = self.run_step(server)
        key, good = next(iter(entries.items())); check_entry(key, good)
        for field, value in (('bibcode', '<script>'), ('bibcode', None), ('arxiv', 'x'), ('bibtex', None), ('bibtex', 'text'), ('bibtex', good['bibtex']+'\x00'),
                             ('bibtex', good['bibtex'][:-1]), ('aastex', good['aastex']+'\nmore'), ('aastex', good['aastex'].replace(key, '')), ('extra', 1)):
            with self.subTest(field=field, value=str(value)[:30]), self.assertRaises(ValueError): check_entry(key, dict(good, **{field: value}))

    def test_build_uses_scix_then_stored_values(self):
        from scripts.content import postcard
        record = RECORDS[1]; new = copy.deepcopy(record); del new['arxiv'], new['citation']
        with StandIn() as server: entries = self.run_step(server)
        entries = {doi(record): entries[doi(record)]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'c.json'; path.write_text(json.dumps({'source': 'SciX', 'entries': entries}))
            with patch.dict(os.environ, SCIX_CITATIONS=str(path)):
                for study in (record, new):  # A new study needs no stored values while SciX answers.
                    html = postcard(study); self.assertIn('adsnote', html); self.assertIn('https://arxiv.org/abs/2511.03625', html)
                self.assertEqual(citation_details(RECORDS[0])['bibtex'], bibtex(RECORDS[0]))
        self.assertNotIn('adsnote', postcard(record)); self.assertIn('>Cite</a>', postcard(record))
        html = postcard(new); self.assertNotIn('>Cite</a>', html); self.assertNotIn('>arXiv</a>', html); self.assertIn('>Journal</a>', html)

    def test_workflow_boundary(self):
        workflows = {p.name: p.read_text() for p in (ROOT/'.github/workflows').glob('*.yml')}
        pages = workflows['pages.yml']
        self.assertEqual(pages.count('secrets.'), 1)
        step = next(s for s in pages.split('\n      - ') if 'secrets.SCIX_API_TOKEN' in s)
        for required in ("if: github.ref == 'refs/heads/main'", 'timeout-minutes: 5', 'run: python -m scripts.scix_citations "$RUNNER_TEMP/scix-citations.json"'): self.assertIn(required, step)
        self.assertLess(pages.index('scripts.scix_citations'), pages.index('python scripts/build.py'))
        for name in ('validate.yml', 'release.yml'): self.assertNotIn('SCIX', workflows[name])
        self.assertNotIn('scix_citations', (ROOT/'scripts/build.py').read_text()+(ROOT/'scripts/preflight.py').read_text())

if __name__ == '__main__':
    unittest.main()
