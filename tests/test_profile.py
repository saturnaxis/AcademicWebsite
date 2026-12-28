import copy,json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import build
class ProfileTests(unittest.TestCase):
 def setUp(self):self.profile=json.loads(build.read('data/profile.json'))
 def test_defaults(self):
  build.validate_profile(self.profile)
  for page in build.PAGES:
   footer=build.render(page).split('<footer>')[1].split('</footer>')[0]
   for url in ('https://github.com/saturnaxis',*self.profile['scholarly'].values()):self.assertIn('href="'+build.esc(url)+'"',footer)
   for key,label in (('x','X'),('linkedin','LinkedIn')): # A profile without a confirmed address is left out.
    url=self.profile['social'][key];self.assertIn(f'>{label}</a>',footer) if url else self.assertNotIn(f'>{label}</a>',footer)
    if url:self.assertIn('href="'+build.esc(url)+'"',footer)
   self.assertEqual(footer.split('</nav>')[0].count('<a '),6)
   self.assertIn('Image credits',footer)
 def test_validation(self):
  for bad in ('javascript:alert(1)','https://github.com.evil.test/user','https://github.com/user?tracking=1','https://github.com/user#x',123):
   profile=copy.deepcopy(self.profile);profile['social']['github']=bad
   with self.assertRaises(ValueError):build.validate_profile(profile)
 def test_optional(self):
  profile=copy.deepcopy(self.profile);profile['social'].update(x='https://x.com/example',linkedin='https://www.linkedin.com/in/example/')
  papers,others=build.render_social(profile,'../');self.assertEqual([others.index(f'>{n}</a>') for n in ('GitHub','X','LinkedIn')],sorted(others.index(f'>{n}</a>') for n in ('GitHub','X','LinkedIn')))
  self.assertIn('../assets/icons/x.svg',others);self.assertIn('ORCID',papers);self.assertNotIn('GitHub',papers)
  profile['social'],profile['scholarly']=(dict.fromkeys(profile[k]) for k in ('social','scholarly'));self.assertEqual(build.render_social(profile,''),('',''))
