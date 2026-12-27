import tempfile, unittest, sys, re
from datetime import datetime, timezone
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import build
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.cards=[];self.images=[];self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='article' and a.get('class')=='project-card':self.cards.append(a)
  if tag=='img':self.images.append(a)
  if tag=='h1':self.h1+=1
class TestBuild(unittest.TestCase):
 def test_footer(self):
  for page in build.PAGES:
   source=build.render(page); self.assertIn(f"© {datetime.now(timezone.utc).year} Billy Quarles",source); self.assertIn("v"+build.read("VERSION").strip(),source)
 def test_catalog(self):
  projects,config=build.load();self.assertTrue(projects);self.assertRegex(config['analyticsMeasurementId'],r'^(?:G-[A-Z0-9]+)?$');self.assertRegex(config['contactEndpoint'],r'^https://formspree\.io/f/[a-z]+$')
 def test_education(self):
  projects,_=build.load(); edu=[p for p in projects if p["category"]=="education"]; self.assertEqual(len({p["artwork"]["path"] for p in edu}),len(edu)); self.assertEqual({p["group"] for p in edu},{"Current course resources","Companion references","Course archives"}); self.assertIn("Course archives",build.render("teaching/dashboard"))
 def test_research(self):
  projects,_=build.load(); research=[p for p in projects if p["category"]=="research"];  self.assertEqual(len({p["artwork"]["path"] for p in research}),len(research)); self.assertEqual({p["group"] for p in research},{"Planetary orbital stability","Exomoons and tides","Climate and habitability","Research guides and tutorials"}); source=build.render("research"); parser=Parser(); parser.feed(source); self.assertEqual(len(parser.cards),len(research)); self.assertTrue(any("exomoons and tides" in a["data-search"] for a in parser.cards))
 def test_games(self):
  projects,_=build.load(); games=[p for p in projects if p["category"]=="games"];  self.assertEqual(len({p["artwork"]["path"] for p in games}),len(games)); self.assertTrue(all(p["homepage"] and p["group"] for p in games)); parser=Parser(); parser.feed(build.render("games")); self.assertEqual(len(parser.cards),len(games)); self.assertTrue(any("platformer" in a["data-search"] for a in parser.cards)); self.assertTrue(any("point-and-click" in a["data-search"] for a in parser.cards)); self.assertTrue(any("role-playing" in a["data-search"] for a in parser.cards))
 def test_navigation_dialog(self):
  for page in build.PAGES:
   source=build.render(page);self.assertIn('id="project-image"',source);self.assertIn('aria-describedby="project-description"',source);self.assertIn('id="project-launch" target="_blank" rel="noopener noreferrer"',source)
   self.assertNotIn('aria-label="Project categories"',source);self.assertEqual(source.split('aria-label="Main navigation">',1)[1].split('</nav>',1)[0].count('aria-current="page"'),1)
   if page=='research': self.assertEqual(source.split('aria-label="Research themes">',1)[1].split('</nav>',1)[0].count('aria-current="page"'),0)
   if page.startswith('research/'): self.assertEqual(source.split('<aside id="research-themes"',1)[1].split('</aside>',1)[0].count('aria-current="page"'),1)
 def test_route_separation(self):
  self.assertEqual(build.CATEGORY_PAGES["education"],"teaching")
  self.assertNotIn("publications",build.CATEGORY_PAGES)
  home=build.render("home");self.assertEqual(home.count('class="category '),4)
  self.assertIn('href="teaching/"',home);self.assertNotIn('href="education/"',home)
  with tempfile.TemporaryDirectory() as d:
   build.build(d);self.assertFalse((Path(d)/"education").exists());self.assertTrue((Path(d)/"teaching/index.html").is_file())
 def test_dashboard(self):
  source=build.render("teaching/dashboard");self.assertIn("<h1>Teaching Dashboard</h1>",source);self.assertIn('data-root="../../"',source);self.assertIn('href="../teaching/dashboard/"',build.render("teaching"));self.assertEqual(source.count('class="project-card"'),14);self.assertNotIn('class="project-card"',build.render("teaching"))
 def test_pages(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);build.build(root)
   projects,_=build.load()
   for page in build.PAGES:
    count=14 if page=="teaching/dashboard" else 0 if page=="teaching" else sum(p["category"]==build.PAGE_CATEGORIES.get(page) for p in projects)
    path=root/'index.html' if page=='home' else root/page/'index.html';source=path.read_text();p=Parser();p.feed(source)
    self.assertEqual(len(p.cards),count);self.assertEqual(p.h1,1);self.assertEqual(len(p.ids),len(set(p.ids)));self.assertEqual('noindex, follow' in source,not build.load_site()['searchable']);self.assertNotIn('mailto:',source);self.assertNotRegex(source,r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}');self.assertNotIn('@@',source)
    if count or page=="teaching":
     alts={x["artwork"]["path"].split('/')[-1]:x["artwork"]["alt"] for x in projects}
     tiles=[a for a in p.images if a.get('src','').split('/')[-1] in alts]
     self.assertEqual(len(tiles),count+(4 if page=="teaching" else 0))
     for a in tiles:
      name=a['src'].split('/')[-1];self.assertEqual(a['alt'],alts[name]);self.assertEqual(bool(a['alt']),not name.startswith('tile-'));self.assertEqual(a['width'],'640');self.assertEqual(a['height'],'360');self.assertTrue((path.parent/a['src']).is_file())
    for link in p.links:
     if link.startswith('#'):self.assertIn(link[1:],p.ids)
     elif not link.startswith('https://'):self.assertTrue((path.parent/link.split("#",1)[0]).exists(),link)
   for page in ('latest-research','about-me','contact-me'):self.assertTrue((root/page/'index.html').exists())
   self.assertFalse((root/'CNAME').exists())
if __name__=='__main__':unittest.main()
