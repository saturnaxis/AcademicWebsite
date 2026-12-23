import json, unittest
from scripts.content import ROOT, load, featured_research
from scripts.build import render
class FeaturedResearchTests(unittest.TestCase):
 def test_selection(self):
  data=load(json.loads((ROOT/'data/projects.json').read_text()))
  ids=json.loads((ROOT/'data/research-featured.json').read_text())
  html=featured_research(data)
  self.assertEqual(html.count('data-postcard-variant="full"'),3)
  for i in ids: self.assertIn('id="paper-'+i+'"',html)
  self.assertNotIn('data-paper-detail',html)
  for invalid in [ids[:2],[ids[0]]*3,ids[:2]+['unknown']]:
   with self.assertRaises(ValueError): featured_research(data,selection=invalid)
 def test_landing(self):
  html=render('research')
  self.assertIn('href="#featured-research"',html)
  self.assertLess(html.index('id="featured-research"'),html.index('id="research-constellation"'))
