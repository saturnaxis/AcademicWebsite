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
   for text,expected in [('(PIA14724)','home'),('Wizard-inspired','research'),('Tatooine-inspired','research/circumbinary-planets')]:
    self.assertEqual(text.lower() in footer.lower(),page==expected,(page,text))
 def test_credits_say_only_what_is_needed(self):
  """A credit names who made a picture; it does not explain what the picture is not, or what is unknown."""
  for page in (*build.PAGES,*build.research_routes(build.load()[0])):
   html=build.render(page)
   for words in ('not a project screenshot','not research data','independently','Owner-supplied','for this site','not NASA','Source / context'):
    self.assertNotIn(words.lower(),html.lower(),(page,words))
   self.assertNotRegex(html,r'</strong>: ?(?:<|$)',page)
 def test_covers_that_need_a_credit_have_one(self):
  credits={p['id'] for p in build.load()[0] if p.get('artwork',{}).get('credit') and p['category']!='games'}
  self.assertEqual(credits,{'Astrobio','IntroAstro','ModernAstro','Cosmology','CBP_stability'})
 def test_native_disclosure(self):
  html=build.render('home');self.assertIn('<details id="artwork-credits"',html);self.assertIn('<summary>Image credits</summary>',html);self.assertIn('class="artwork-info"',html);self.assertIn('class="artwork-overlay" hidden',html)
 def test_browser_contract(self):
  root=Path(__file__).resolve().parents[1]
  for path in (root/'tests').glob('*.py'):
   if path==Path(__file__): continue
   self.assertNotIn('data-art'+'-',path.read_text(),path.name)
  for name in ('http_browser','header_browser','theme_browser'):
   self.assertIn('verify_home_artwork(page, theme', (root/'tests'/f'{name}.py').read_text())
  for mode in ('light','dark'):
   self.assertTrue((root/'assets/images'/f'kepler16-{mode}.webp').is_file())
   self.assertIn(f'--hero-art-{mode}:url', (root/'css/site.css').read_text())

 def test_state_aware_featured_contract(self):
  from unittest.mock import Mock
  from browser_support import verify_target
  page=Mock(viewport_size={'width':1440,'height':900}); target=Mock()
  target.bounding_box.return_value=None; target.is_visible.return_value=False
  target.evaluate.return_value='<button>Close credits</button>'
  with self.assertRaisesRegex(AssertionError,'Close credits'):
   verify_target(page,target,1440,'closed overlay')
  target.bounding_box.return_value={'x':10,'width':44,'height':44}
  verify_target(page,target,1440,'open overlay')
  source=(Path(__file__).resolve().parents[1]/'tests/http_browser.py').read_text()
  self.assertIn('verify_artwork_states(page,grid,width)',source)

 def test_hero_theme_credit_contract(self):
  html=build.render('home')
  self.assertEqual(html.count('data-credit-theme="dark"'),1)
  self.assertEqual(html.count('data-credit-theme="light"'),1)
  self.assertNotIn('data-credit-theme=',build.render('research'))
  footer=html.split('<footer>')[1].split('</footer>')[0]
  self.assertIn('PIA14724',footer)
  self.assertIn('AI-generated hypothetical rocky circumbinary landscape',footer)
