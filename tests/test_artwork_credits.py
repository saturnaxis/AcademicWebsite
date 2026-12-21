import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import build
class ArtworkCreditsTests(unittest.TestCase):
 def test_page_scope(self):
  for page in (*build.PAGES,*build.research_routes(build.load()[0])):
   html=build.render(page); footer=html.split('<footer>')[1].split('</footer>')[0]
   self.assertEqual(html.count('id="artwork-credits"'),1)
   self.assertNotIn('hero-credit',html)
   for text,expected in [('PIA14724','home'),('Wizard-inspired','research'),('Tatooine-inspired','research/circumbinary-planets'),('Teaching caricature','teaching')]:
    self.assertEqual(text.lower() in footer.lower(),page==expected,(page,text))
 def test_native_disclosure(self):
  html=build.render('home');self.assertIn('<details id="artwork-credits"',html);self.assertIn('<summary>Image credits</summary>',html);self.assertIn('href="#artwork-credits"',html)
