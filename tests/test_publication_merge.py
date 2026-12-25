import json, unittest
from scripts.publication_merge import doi, scholarly_links, scix_url
from scripts.content import postcard, ROOT
B='2026ApJ..1234.0456Q'
class LinkTests(unittest.TestCase):
    def setUp(self): self.local=json.loads((ROOT/'data/publications.json').read_text())
    def test_links(self):
        self.assertNotIn('scix',scholarly_links(self.local[0])); self.assertNotIn('software',scholarly_links({'links':{'software':'https://example.org/x'}}))
        self.assertEqual(scholarly_links({'bibcode':B,'links':{}}),{'scix':scix_url(B)}); self.assertIsNone(scix_url('../secret'))
        h=postcard(dict(self.local[0],bibcode=B)); self.assertIn(scix_url(B),h); self.assertIn('target="_blank" rel="noopener noreferrer"',h)
    def test_doi(self):
        for value in ('10.1/x',None,'https://example.org/10.1234/x'): self.assertIsNone(doi(value))
        self.assertEqual({doi(v) for v in ('https://doi.org/10.1234/AB','doi: 10.1234/ab','10.1234/Ab')},{'10.1234/ab'})
