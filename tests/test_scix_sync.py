import tempfile
import unittest
from pathlib import Path
from scripts.scix_sync import FixtureClient, SyncError, retrieve, refresh_fixture, FIELDS

BIB = "2026" + "ApJ.." + "1234" + "." + "0456" + "Q"
DOC = dict(bibcode=BIB, title=['Synthetic paper'], author=['Fixture, A'], property=['REFEREED'], doi=['10.1234/test'], citation_count=2, abstract='excluded')

class SciXTests(unittest.TestCase):
    def client(self, responses):
        self.calls = []; self.delays = []
        def transport(url, payload, headers, timeout):
            self.calls.append((url, payload, headers, timeout))
            return responses.pop(0)
        return FixtureClient(transport, synthetic=True, sleep=self.delays.append)
    def search(self, docs=None, total=1):
        return (200, {}, {'response': {'numFound': total, 'docs': [DOC] if docs is None else docs}})
    def metrics(self):
        return (200, {}, {'paper_count': 1, 'citation_count': 2, 'h_index': 1})
    def test_success(self):
        c = self.client([self.search(), self.metrics(), self.metrics()])
        s = retrieve(c, 'fixture', {BIB})
        self.assertNotIn('abstract', s['publications'][0]); self.assertEqual(s['metrics']['all']['h_index'], 1)
        self.assertEqual(self.calls[0][1]['fl'], ','.join(FIELDS)); self.assertTrue(self.calls[0][0].startswith('https://'))
        self.assertEqual(self.calls[0][2]['Authorization'], 'Bearer synthetic-token')
    def test_gate(self):
        with self.assertRaises(SyncError): FixtureClient(None, synthetic=True, live=True)
        with self.assertRaises(SyncError): FixtureClient(None)
    def test_retry(self):
        c = self.client([(429, {'Retry-After':'3'}, {}), self.search(), self.metrics(), self.metrics()])
        retrieve(c, 'fixture', {BIB}); self.assertEqual(self.delays, [3])
    def test_failures(self):
        for response in [self.search([], 1), self.search(total=10000), self.search([dict(DOC, citation_count=-1)]), self.search([dict(DOC, bibcode='bad')]), (401, {}, {'secret':'never print'})]:
            with self.subTest(response=response):
                with self.assertRaises(SyncError): retrieve(self.client([response]), 'fixture', {BIB})
    def test_identity(self):
        with self.assertRaisesRegex(SyncError, 'Unreviewed'): retrieve(self.client([self.search()]), 'fixture', {'other'})
    def test_atomic(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'scix-fixture-snapshot.json'; p.write_text('old')
            with self.assertRaises(SyncError): refresh_fixture(p, self.client([self.search(), (403, {}, {})]), 'fixture', {BIB})
            self.assertEqual(p.read_text(), 'old')
            refresh_fixture(p, self.client([self.search(), self.metrics(), self.metrics()]), 'fixture', {BIB})
            self.assertIn('synthetic', p.read_text())
    def test_pagination(self):
        other = dict(DOC, bibcode=BIB[:-1]+'X', doi=['10.1234/other'])
        m = (200, {}, {'paper_count':2,'h_index':1})
        c = self.client([self.search(total=2), self.search([other],2), m,m])
        self.assertEqual(len(retrieve(c,'fixture',{BIB,other['bibcode']},page_size=1)['publications']),2)
        self.assertEqual(self.calls[1][1]['start'],1)
    def test_duplicate(self):
        other = dict(DOC, bibcode=BIB[:-1]+'X')
        with self.assertRaisesRegex(SyncError,'Conflicting'): retrieve(self.client([self.search([DOC,other],2)]),'fixture',{BIB,other['bibcode']})
