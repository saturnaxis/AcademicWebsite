import json, tempfile, unittest, sys
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import build
class Parser(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[];self.cards=[];self.buttons=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
        if tag=='article' and a.get('class')=='project-card':self.cards.append(a)
        if tag=='button' and 'data-project-detail' in a:self.buttons.append(a['data-project-detail'])
class TestBuild(unittest.TestCase):
    def test_project_catalog(self):
        projects,config=build.load()
        self.assertEqual(len(projects),22)
        self.assertEqual({p['category'] for p in projects},{'education','research','games'})
        self.assertEqual(config,{'analyticsMeasurementId':'','contactEndpoint':''})
    def test_html(self):
        p=Parser();source=build.render();p.feed(source)
        self.assertEqual(len(p.ids),len(set(p.ids)))
        self.assertEqual(len(p.cards),22)
        self.assertEqual(len(set(p.buttons)),22)
        for link in p.links:
            if link.startswith('#'):self.assertIn(link[1:],p.ids)
        self.assertNotIn('mailto:',source)
        self.assertNotIn('@@',source)
    def test_output(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            build.build(root/'site',root/'preview.html')
            for f in ('index.html','assets/images/portrait.jpg','assets/images/carina.jpg','css/site.css','js/site.js','teaching/index.html','latest-research/index.html','about-me/index.html','publications/index.html','contact-me/index.html','.nojekyll'):
                self.assertTrue((root/'site'/f).is_file(),f)
            preview=(root/'preview.html').read_text()
            self.assertIn('data:image/jpeg;base64,',preview)
            self.assertNotIn('src="assets/images/',preview)
            self.assertNotIn('<script defer src=',preview)
            self.assertFalse((root/'site'/'CNAME').exists())
if __name__=='__main__':unittest.main()
