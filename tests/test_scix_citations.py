"""SciX retrieval against a local stand-in server. No test contacts SciX."""
import copy
import io
import json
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
from scripts.citation import SNAPSHOT, aastex, bibcode, bibtex, bibtex_field, check_entry, citation_details, corrected, differences, doi, metrics, read_snapshot, work_key
from scripts.papers import load_listed, listed_row, surname

ROOT = Path(__file__).resolve().parents[1]
TOKEN = 'private-test-marker-0123456789'
RECORDS = json.loads((ROOT/'data/publications.json').read_text())
# Entries for every stored study, written by the formatter code that SciX publishes.
EXPORT = json.loads((ROOT/'tests/scix_export.json').read_text())
DOCS = [{'bibcode': bibcode(r), 'doi': [doi(r).upper()], 'identifier': ['arXiv:'+r['arxiv'], doi(r), bibcode(r)], 'citation_count': n} for n, r in enumerate(RECORDS)]
LISTED = load_listed()
ORCID = '0000-0002-9644-8330'

def listed_code(r): return r.get('bibcode') or (f'{r["year"]}arXiv{r["arxiv"].replace(".", "")}X' if r['kind'] == 'preprint' else f'{r["year"]}Test..{r["id"].encode().hex()[:9]}')

def listed_answer(r, count=5):
    """What SciX could say about one listed paper: invented first names, no real counts."""
    code, last = listed_code(r), [surname(a) for a in r['authors']]
    if 'more_authors' in r: last += ['Quarles', 'Added']
    number = r.get('doi') or '10.48550/arXiv.'+r['arxiv']
    doc = {'bibcode': code, 'doi': [number], 'identifier': [code, number]+(['arXiv:'+r['arxiv']] if 'arxiv' in r else []), 'author': [f'{n}, Test M.' for n in last],
           'citation_count': count, 'doctype': 'eprint' if r['kind'] == 'preprint' else 'article', 'property': []}
    names = ' and '.join(f'{{{n}}}, Test M.' for n in last)
    fields = [f'author = {{{names}}}', f'title = "{{{r["title"]}}}"', f'year = {r["year"]}', *(f'{k} = {{{r[f]}}}' for k, f in (('volume', 'volume'), ('pages', 'page')) if f in r), f'doi = {{{number}}}']
    if 'arxiv' in r: fields += ['archivePrefix = {arXiv}', f'eprint = {{{r["arxiv"]}}}']
    return doc, f'@ARTICLE{{{code},\n       '+',\n       '.join(fields)+'\n}', f'\\bibitem[{last[0]} et al.({r["year"]})]{{{code}}} {last[0]}, T.~M., et al.\\ {r["year"]}. doi:{number}'

ANSWERS = [listed_answer(r) for r in LISTED]
WORKS = RECORDS+LISTED
DOCS += [a[0] for a in ANSWERS]
ENTRIES = {'bibtex': '\n\n'.join([EXPORT['bibtex'].strip(), *(a[1] for a in ANSWERS)]), 'aastex': '\n'.join([EXPORT['aastex'].strip(), *(a[2] for a in ANSWERS)])}
READING = 10  # Requests: search, BibTeX and AASTeX for two groups of DOIs and the preprints, and one search for new papers.

class StandIn:
    """Answers like SciX; each test may replace one answer."""
    def __init__(self, docs=DOCS, bibtex=ENTRIES['bibtex'], aastex=ENTRIES['aastex'], failures=(), unlisted=()):
        self.docs, self.exports, self.failures, self.requests = docs, {'bibtex': bibtex, 'aastex': aastex}, list(failures), []
        self.unlisted = list(unlisted)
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
            query = parse_qs(urlsplit(path).query)['q'][0]
            if query.startswith('orcid:'): return {'response': {'docs': self.docs+self.unlisted}}
            wanted, numbers = set(re.findall(r'"([^"]+)"', query)), set(re.findall(r'arXiv:[\d.]+', query))
            docs = [d for d in self.docs if wanted & {v.lower() for v in d['doi']} or numbers & set(d['identifier'])]
            return {'response': {'numFound': len(docs), 'start': 0, 'docs': docs}}
        return {'msg': 'Retrieved abstracts', 'export': self.exports[path.rsplit('/', 1)[1]]}

    def __enter__(self):
        threading.Thread(target=self.server.serve_forever, args=(.01,), daemon=True).start(); return self
    def __exit__(self, *args):
        self.server.shutdown(); self.server.server_close()

SAVED = SNAPSHOT  # The file on main; setUp hides it from the other tests.

class SciXCitationTests(unittest.TestCase):
    def setUp(self):
        """The site may already have its saved SciX file; each test starts without one."""
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup); self.folder = Path(folder.name)
        absent = patch('scripts.citation.SNAPSHOT', self.folder/'absent.json'); absent.start(); self.addCleanup(absent.stop)

    def run_step(self, server=None, token=TOKEN, saved=None, event='push', today='2026-12-23'):
        """The deployment step as the workflow runs it."""
        self.waits = []
        with tempfile.TemporaryDirectory() as folder:
            output, env, summary = (Path(folder)/n for n in ('citations.json', 'env', 'summary'))
            if saved is not None: output.write_text(json.dumps(saved))
            environ = {'GITHUB_OUTPUT': str(env), 'GITHUB_STEP_SUMMARY': str(summary), 'GITHUB_EVENT_NAME': event} | ({'SCIX_API_TOKEN': token} if token is not None else {})
            connect = lambda value: sc.Client(value, base=server.base if server else 'http://127.0.0.1:9/', sleep=self.waits.append)
            with redirect_stdout(io.StringIO()) as printed: self.assertEqual(sc.main(output, environ, connect, today), 0)
            written = [p.read_text() if p.exists() else '' for p in (output, env, summary)]
        self.printed = printed.getvalue()
        for text in (*written, self.printed): self.assertNotIn(TOKEN, text)
        self.saved = json.loads(written[0]) if written[0] else None
        self.assertEqual(written[1], 'updated=true\n' if self.saved != saved else '')
        return json.loads(written[0])['entries'] if written[0] else {}

    def test_every_study_comes_from_scix(self):
        with StandIn() as server: entries = self.run_step(server)
        self.assertEqual(set(entries), {work_key(r) for r in WORKS})
        for r in RECORDS:
            entry = entries[doi(r)]
            self.assertEqual((entry['arxiv'], entry['bibcode']), (r['arxiv'], bibcode(r)))
            self.assertIn('adsnote', entry['bibtex']); self.assertTrue(entry['aastex'].startswith('\\bibitem['))
        self.assertIn(f'Papers from SciX: {len(WORKS)} of {len(WORKS)}', self.printed); self.assertNotIn('::warning::', self.printed)
        self.assertEqual([(m, urlsplit(p).path) for m, p, _, _ in server.requests],
                         [('GET', '/v1/search/query'), ('POST', '/v1/export/bibtex'), ('POST', '/v1/export/aastex')]*3+[('GET', '/v1/search/query')])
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
        with StandIn(failures=[(503, {'Retry-After': '1'}, {})]) as server: self.assertEqual(len(self.run_step(server)), len(WORKS))
        self.assertEqual(self.waits, [1])

    def test_first_reading_then_once_a_month(self):
        with StandIn() as server:
            self.run_step(server); first = self.saved; self.assertEqual((first['source'], first['retrieved']), ('SciX', '2026-12-23'))
            self.assertEqual(len(server.requests), READING)
            for event, today in (('push', '2026-12-23'), ('push', '2027-03-04'), ('workflow_dispatch', '2027-03-04'), ('schedule', '2026-12-31')):
                with self.subTest(event=event, today=today):
                    self.run_step(server, saved=first, event=event, today=today); self.assertEqual(self.saved, first)
                    self.assertEqual(len(server.requests), READING); self.assertIn('SciX was not contacted', self.printed)
            self.run_step(server, saved=first, event='schedule', today='2027-01-01')
            self.assertEqual(self.saved, dict(first, retrieved='2027-01-01')); self.assertEqual(len(server.requests), 2*READING)

    def test_the_older_file_is_completed_once(self):
        """The file of December 24, 2026 holds the seventeen studies without counts, so the next deployment reads everything."""
        with StandIn() as server:
            self.run_step(server); full = self.saved
            older = dict(full, retrieved='2026-12-24', entries={doi(r): {k: full['entries'][doi(r)][k] for k in ('arxiv', 'bibcode', 'bibtex', 'aastex')} for r in RECORDS})
            self.run_step(server, saved=older, today='2026-12-26'); self.assertEqual(self.saved, dict(full, retrieved='2026-12-26'))
        with StandIn(failures=[(401, {}, {})]) as server: self.run_step(server, saved=older, today='2026-12-26')
        self.assertEqual(self.saved, older)  # A refused token loses nothing.

    def test_a_failed_month_keeps_the_saved_file(self):
        with StandIn() as server: self.run_step(server)
        first, ident = self.saved, doi(RECORDS[0])
        later = dict(saved=first, event='schedule', today='2027-01-01')
        with StandIn(failures=[(401, {}, {})]) as server: self.run_step(server, **later)
        self.assertEqual(self.saved, first)
        with StandIn(docs=DOCS[1:]) as server: self.run_step(server, **later)  # One paper without an answer keeps its last one.
        self.assertEqual(self.saved['entries'][ident], first['entries'][ident]); self.assertEqual(self.saved['retrieved'], '2027-01-01')
        removed = dict(first, entries=first['entries'] | {'10.1/removed': dict(first['entries'][ident], bibtex=first['entries'][ident]['bibtex'].replace(ident, '10.1/removed'), aastex=first['entries'][ident]['aastex'].replace(ident, '10.1/removed'))})
        with StandIn() as server: self.assertNotIn('10.1/removed', self.run_step(server, **dict(later, saved=removed)))

    def test_a_damaged_file_stops_the_build(self):
        with StandIn() as server: self.run_step(server)
        path = self.folder/'saved.json'; path.write_text(json.dumps(self.saved)); self.assertEqual(read_snapshot(path), self.saved)
        for change in (dict(source='x'), dict(retrieved='2026-13-01'), dict(retrieved=None), dict(entries=[]), dict(extra=1), dict(entries={'10.1/x': {}})):
            with self.subTest(change=change), self.assertRaises(ValueError):
                path.write_text(json.dumps(self.saved | change)); read_snapshot(path)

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
                 'did not pass': dict(bibtex=ENTRIES['bibtex'].replace(doi(first), '10.1/other'))}
        for reason, answer in cases.items():
            with self.subTest(reason), StandIn(**answer) as server:
                entries = self.run_step(server)
                self.assertNotIn(doi(first), entries); self.assertEqual(len(entries), len(WORKS)-1); self.assertIn(reason, self.printed)
        with StandIn(docs=changed(identifier=[])) as server: self.assertIsNone(self.run_step(server)[doi(first)]['arxiv'])

    def test_batches(self):
        with patch.object(sc, 'BATCH', 4), StandIn() as server: self.assertEqual(len(self.run_step(server)), len(WORKS))
        self.assertEqual(len(server.requests), 3*-(-(len(WORKS)-1)//4)+4)

    def test_counts_and_h_index(self):
        with StandIn() as server: self.run_step(server)
        path = self.folder/'m.json'; path.write_text(json.dumps(self.saved))
        with patch('scripts.citation.SNAPSHOT', path):
            total = sum(range(len(RECORDS)))+5*len(LISTED)
            self.assertEqual(metrics(WORKS), dict(retrieved='2026-12-23', citations=total, h=8, counted=len(WORKS), works=len(WORKS)))
            for counts, h in (((0, 0), 0), ((9,), 1), ((3, 3, 3), 3), ((10, 8, 5, 4, 3), 4), ((25, 8, 5, 3, 3), 3)):
                with patch('scripts.citation.saved_entry', side_effect=[{'citations': c} for c in counts]): self.assertEqual(metrics(counts)['h'], h)
        self.assertIsNone(metrics(WORKS))

    def test_listed_papers_gain_what_scix_adds(self):
        shortened = next(r for r in LISTED if 'more_authors' in r); preprint = next(r for r in LISTED if r['kind'] == 'preprint'); early = next(r for r in LISTED if r['kind'] == 'article' and 'volume' not in r)
        docs = copy.deepcopy(DOCS); bibtex_text = ENTRIES['bibtex']; code = listed_code(preprint)
        doc = next(d for d in docs if d['bibcode'] == code)
        doc.update(doi=['10.48550/arXiv.'+preprint['arxiv'], '10.3847/1538-3881/test1'], doctype='article', property=['REFEREED'], pub='The Astronomical Journal', pubdate='2027-02-00', volume='173', page=['41'])
        old = listed_answer(early)[1]; bibtex_text = bibtex_text.replace(old, re.sub(r'pages = \{[^}]*\}', 'volume = {542},\n       pages = {L139-L144}', old))
        with StandIn(docs=docs, bibtex=bibtex_text) as server: self.run_step(server)
        self.assertIn('published as https://doi.org/10.3847/1538-3881/test1', self.printed)
        path = self.folder/'p.json'; path.write_text(json.dumps(self.saved)); read_snapshot(path)
        with patch('scripts.citation.SNAPSHOT', path):
            row = listed_row(shortened); self.assertNotIn('more_authors', row); self.assertEqual(row['authors'][:len(shortened['authors'])], shortened['authors']); self.assertEqual(row['authors'][-2:], ['Quarles, Test M.', 'Added, Test M.'])
            row = listed_row(preprint); self.assertEqual([row[k] for k in ('id', 'kind', 'venue', 'year', 'month', 'volume', 'page', 'doi', 'arxiv')], [preprint['id'], 'article', 'The Astronomical Journal', 2027, 2, 173, '41', '10.3847/1538-3881/test1', preprint['arxiv']])
            reviewed = dict({k: v for k, v in row.items() if k not in ('cite', 'bibcode')}, venue='Reviewed'); self.assertEqual(listed_row(reviewed)['venue'], 'Reviewed'); self.assertTrue(listed_row(reviewed)['cite']['bibtex'])
            row = listed_row(early); self.assertEqual((row['volume'], row['page']), (542, 'L139'))
        with StandIn() as server: self.assertNotIn('published', self.run_step(server)[preprint['arxiv']])
        self.assertEqual(listed_row(preprint), preprint)

    def test_another_author_list_is_not_used(self):
        shortened = next(r for r in LISTED if 'more_authors' in r); docs = copy.deepcopy(DOCS)
        next(d for d in docs if d['bibcode'] == listed_code(shortened))['author'][0] = 'Someone, Else'
        with StandIn(docs=docs) as server: self.assertNotIn('authors', self.run_step(server)[work_key(shortened)])
        self.assertIn(shortened['id']+': the author list stays shortened', self.printed)

    def test_new_papers_are_only_reported(self):
        new = {'bibcode': '2027AJ....173...99Q', 'doi': ['10.1/new'], 'identifier': []}; known = {'bibcode': '2020arXiv200407783K', 'doi': ['10.48550/arXiv.2004.07783'], 'identifier': ['arXiv:2004.07783']}
        with StandIn(unlisted=[new, known]) as server: entries = self.run_step(server)
        self.assertEqual(len(entries), len(WORKS)); self.assertNotIn('200407783K', self.printed)
        self.assertIn('Possible new paper, not on the site: https://scixplorer.org/abs/2027AJ....173...99Q/abstract', self.printed)
        self.assertIn(f'orcid%3A{ORCID}', server.requests[-1][1])

    def test_a_failure_after_the_papers_loses_nothing(self):
        for at, lost in ((6, 1), (9, 0)):  # The preprints, then the search for new papers.
            with self.subTest(at=at), StandIn() as server:
                answer = server.answer
                def broken(path, body, server=server, answer=answer, at=at): return [] if len(server.requests) == at+1 else answer(path, body)
                server.answer = broken; self.assertEqual(len(self.run_step(server)), len(WORKS)-lost)
                self.assertIn('Preprints were not read' if lost else 'New papers were not looked for', self.printed)

    def test_entry_checks(self):
        with StandIn() as server: entries = self.run_step(server)
        key, good = next(iter(entries.items())); check_entry(key, good)
        for field, value in (('bibcode', '<script>'), ('bibcode', None), ('arxiv', 'x'), ('bibtex', None), ('bibtex', 'text'), ('bibtex', good['bibtex']+'\x00'),
                             ('bibtex', good['bibtex'][:-1]), ('citations', -1), ('citations', '5'), ('authors', []), ('authors', ['a@example.edu']), ('published', {}), ('aastex', good['aastex']+'\nmore'), ('aastex', good['aastex'].replace(key, '')), ('extra', 1)):
            with self.subTest(field=field, value=str(value)[:30]), self.assertRaises(ValueError): check_entry(key, dict(good, **{field: value}))

    def test_build_uses_scix_then_stored_values(self):
        from scripts.content import postcard
        record = RECORDS[1]; new = copy.deepcopy(record); del new['arxiv'], new['citation']
        with StandIn() as server: entries = self.run_step(server)
        entries = {doi(record): entries[doi(record)]}
        path = self.folder/'c.json'; path.write_text(json.dumps(dict(self.saved, entries=entries)))
        with patch('scripts.citation.SNAPSHOT', path):
            for study in (record, new):  # A new study needs no stored values once SciX has answered.
                html = postcard(study); self.assertIn('adsnote', html); self.assertIn('https://arxiv.org/abs/2511.03625', html)
            self.assertEqual(citation_details(RECORDS[0])['bibtex'], bibtex(RECORDS[0]))
        self.assertNotIn('adsnote', postcard(record)); self.assertIn('>Cite</a>', postcard(record))
        html = postcard(new); self.assertNotIn('>Cite</a>', html); self.assertNotIn('>arXiv</a>', html); self.assertIn('>Journal</a>', html)

    def test_reviewed_values_replace_known_scix_errors(self):
        """SciX had these errors on December 24, 2026; the citation popup never shows them."""
        one = lambda text, name: ' '.join(bibtex_field(text, name)[0].split())
        records = {r['id']: r for r in RECORDS}
        kipping, beichman, wagner = (records[i] for i in ('kipping-2022-exomoon-survey', 'beichman-2025-worlds-next-door', 'wagner-2025-astrometry'))
        def scix(record, *changes):
            text = bibtex(record)
            for old, new in changes: self.assertIn(old, text); text = text.replace(old, new)
            note = ',\n      adsnote = {Provided by SciX}\n}'
            return {'arxiv': record['arxiv'], 'bibcode': bibcode(record), 'bibtex': text[:-2]+note, 'aastex': 'old'}
        cases = ((kipping, scix(kipping, ('month = mar', 'month = jan'), (',\n       number = {3}', '')), ('month = mar', 'number = {3}'), ('month', 'number')),
                 (beichman, scix(beichman, ('{Ygouf}, Marie', '{Marie Ygouf}')), ('{Ygouf}, Marie and {Zilinskas}, Mantas}',), ('author',)),
                 (wagner, scix(wagner, ('{Worden}, S. Pete', '{Pete Worden}, S.')), ('{Worden}, S. Pete and',), ('author',)))
        for record, entry, expected, fields in cases:
            with self.subTest(record['id']):
                fixed = corrected(entry, record)
                for value in expected: self.assertIn(value, ' '.join(fixed['bibtex'].split()))
                self.assertIn('adsnote', fixed['bibtex']); self.assertEqual(fixed['bibtex'].count('{'), fixed['bibtex'].count('}'))
                self.assertEqual(fixed['aastex'], aastex(record)); self.assertEqual(differences(entry, record), [])
                self.assertEqual(corrected(fixed, record), fixed)  # A correction at SciX changes nothing here.
                unlisted = copy.deepcopy(record); del unlisted['citation']['corrects']
                self.assertEqual(corrected(entry, unlisted), entry); self.assertEqual(tuple(differences(entry, unlisted)), fields)
        if SAVED.exists():
            for record in RECORDS:
                if (entry := read_snapshot(SAVED)['entries'].get(doi(record))): check_entry(doi(record), corrected(entry, record))

    def test_a_new_difference_is_named_in_the_run_summary(self):
        with StandIn() as server:
            server.exports['bibtex'] = server.exports['bibtex'].replace('month = jan', 'month = feb', 1).replace('volume = {415}', 'volume = {999}'); self.run_step(server)
        self.assertEqual(self.printed.count('SciX differs from the reviewed month'), 2)  # The warning and the summary.
        self.assertEqual(self.printed.count('kaib-2024-kuiper-belt: SciX differs from the reviewed volume'), 2)

    def test_workflow_boundary(self):
        workflows = {p.name: p.read_text() for p in (ROOT/'.github/workflows').glob('*.yml')}
        pages = workflows['pages.yml']
        self.assertEqual(pages.count('secrets.'), 2)  # The second one is the SerpApi key of the step after it.
        step = next(s for s in pages.split('\n      - ') if 'secrets.SCIX_API_TOKEN' in s)
        for required in ("if: github.ref == 'refs/heads/main'", 'timeout-minutes: 5', 'id: scix'): self.assertIn(required, step)
        self.assertTrue(step.endswith('run: python -m scripts.scix_citations'))
        self.assertLess(pages.index('scripts.scix_citations'), pages.index('python scripts/build.py'))
        self.assertIn("schedule:\n    - cron: '23 9 1 * *'", pages)
        save = pages.split('\n  save-citations:\n')[1].split('\n  milestone:\n')[0]
        for required in ("needs.build.outputs.citations == 'true'", 'needs: [build, deploy]', 'contents: write', 'git add data/scix-citations.json data/scholar-metrics.json\n', 'pattern: saved-*', 'merge-multiple: true'): self.assertIn(required, save)
        self.assertEqual(save.count('git add'), 1); self.assertNotIn('secrets.', save)
        self.assertEqual(pages.count('contents: write'), 2)  # The save and milestone jobs; the build stays read-only.
        for name in ('validate.yml', 'release.yml'): self.assertNotIn('SCIX', workflows[name])
        self.assertNotIn('scix_citations', (ROOT/'scripts/build.py').read_text()+(ROOT/'scripts/preflight.py').read_text())

if __name__ == '__main__':
    unittest.main()
