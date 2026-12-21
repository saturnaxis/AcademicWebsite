import copy, unittest, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import build
class InventoryTests(unittest.TestCase):
 def test_dynamic_counts(self):
  projects,config=build.load()
  for cat in build.GROUPS:
   original=[p for p in projects if p['category']==cat]
   extra=copy.deepcopy(original[0]);extra.update(id='TestInventory',repo='https://github.com/saturnaxis/TestInventory',homepage=None)
   with patch.object(build,'load',return_value=(projects+[extra],config)):
    self.assertIn(f'{len(original)+1} projects',build.render('home'))
    if cat=="education":
     with self.assertRaisesRegex(ValueError,"Unclassified teaching resource"):build.render("teaching/dashboard")
    else:self.assertEqual(build.render(build.CATEGORY_PAGES[cat]).count('class="project-card"'),len(original)+1)
 def test_wrong_destination_and_group(self):
  projects,_=build.load()
  for key,value in [('homepage','https://saturnaxis.github.io/OtherRepo/'),('group','Unknown group'),('public',False)]:
   p=copy.deepcopy(projects[0]);p[key]=value
   with self.assertRaises(ValueError):build.validate_projects([p])
 def test_provenance_coverage(self):
  doc=build.read('Design/PROJECT_ARTWORK.md')
  for asset in (build.ROOT/'assets/images').iterdir():self.assertIn(f'`{asset.name}`',doc)
