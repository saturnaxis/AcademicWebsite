import unittest, json
from copy import deepcopy
from scripts.publication_merge import merge_fixture, scholarly_links, scix_url
from scripts.scix_sync import SyncError
from scripts.content import postcard, ROOT
B='2026ApJ..1234.0456Q'
C='2026ApJ..1234.0457Q'
class MergeTests(unittest.TestCase):
    def setUp(self):
        self.local=json.loads((ROOT/'data/publications.json').read_text())
        self.p={'bibcode':B,'doi':[self.local[0]['links']['publication'].upper()],'title':'Fixture','authors':['Fixture']}
    def merge(self, *papers, **kwargs):
        return merge_fixture(self.local,{'synthetic':True,'publications':list(papers)},**kwargs)
    def test_preserve(self):
        old=deepcopy(self.local); r=self.merge(self.p)['publications'][0]
        self.assertEqual(self.local,old)
        self.assertEqual({k:r[k] for k in old[0]},old[0]); self.assertEqual(r['bibcode'],B)
        h=postcard(r); self.assertIn(scix_url(B),h); self.assertIn('target="_blank" rel="noopener noreferrer"',h)
    def test_new(self):
        p=dict(self.p,doi=['10.1234/new']); a=self.merge(p); self.assertEqual(a['publications'],self.local)
        self.assertEqual(a['bibliography_only'],self.merge(p)['bibliography_only'])
    def test_alias(self):
        p=dict(self.p,doi=['10.1234/new']); id=self.local[0]['id']; r=self.merge(p,aliases={B:id},overrides={id:{'result':'Reviewed'}})['publications'][0]
        self.assertEqual(r['result'],'Reviewed'); self.assertEqual(r['links'],self.local[0]['links'])
    def test_conflict(self):
        with self.assertRaises(SyncError): self.merge(self.p,aliases={B:self.local[1]['id']})
        with self.assertRaises(SyncError): self.merge(self.p,dict(self.p,bibcode=C))
        with self.assertRaises(SyncError): merge_fixture(self.local,{'synthetic':False})
    def test_links(self):
        self.assertNotIn('scix',scholarly_links(self.local[0])); self.assertNotIn('software',scholarly_links({'links':{'software':'https://example.org/x'}}))
        self.assertEqual(scholarly_links({'bibcode':B,'links':{}}),{'scix':scix_url(B)})
