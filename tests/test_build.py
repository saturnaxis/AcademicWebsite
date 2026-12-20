import tempfile, unittest, sys, re
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import build
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.cards=[];self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='article' and a.get('class')=='project-card':self.cards.append(a)
  if tag=='h1':self.h1+=1
class TestBuild(unittest.TestCase):
 def test_catalog(self):
  projects,config=build.load();self.assertEqual(len(projects),22);self.assertEqual(config,{'analyticsMeasurementId':'','contactEndpoint':''})
 def test_pages(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);build.build(root)
   for page,count in zip(build.PAGES,[0,11,8,3,0,0]):
    path=root/'index.html' if page=='home' else root/page/'index.html';source=path.read_text();p=Parser();p.feed(source)
    self.assertEqual(len(p.cards),count);self.assertEqual(p.h1,1);self.assertEqual(len(p.ids),len(set(p.ids)));self.assertIn('noindex, follow',source);self.assertNotIn('mailto:',source);self.assertNotRegex(source,r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}');self.assertNotIn('@@',source)
    for link in p.links:
     if link.startswith('#'):self.assertIn(link[1:],p.ids)
     elif not link.startswith('https://'):self.assertTrue((path.parent/link).exists(),link)
   for page in ('teaching','latest-research','about-me','contact-me'):self.assertTrue((root/page/'index.html').exists())
   self.assertFalse((root/'CNAME').exists())
if __name__=='__main__':unittest.main()
