import copy, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import build
class PrivacyTests(unittest.TestCase):
 def test_config(self):
  for config in ({'analyticsMeasurementId':'G-TEST123','contactEndpoint':'https://formspree.io/f/mock123'}, {'analyticsMeasurementId':'','contactEndpoint':''}): build.validate_config(config)
  for key,value in [('contactEndpoint','https://formspree.io.evil/f/test'),('contactEndpoint','https://formspree.io/f/test?secret=x'),('analyticsMeasurementId','G-TEST\n'),('analyticsMeasurementId',123),('secret','hidden')]:
   config={'analyticsMeasurementId':'','contactEndpoint':''};config[key]=value
   with self.assertRaises(ValueError):build.validate_config(config)
 def test_metadata(self):
  projects,_=build.load()
  for key,value in [('public',False),('repo','javascript:alert(1)'),('homepage','https://saturnaxis.github.io:443/foo'),('homepage','https://saturnaxis.github.io/../foo'),('category','other'),('group','other'),('secret','hidden'),('artwork',{'path':'assets/images/../secret','alt':'','credit':'test'})]:
   modified=copy.deepcopy(projects);modified[0][key]=value
   with self.assertRaises(ValueError):build.validate_projects(modified)
  with self.assertRaises(ValueError):build.validate_projects(projects+[projects[0]])
 def test_safe_markup(self):
  for page in (*build.PAGES,*build.research_routes(build.load()[0])):
   html=build.render(page);self.assertIn('id="contact-form" method="dialog"',html);self.assertIn('id="contact-fields" disabled',html);self.assertIn('type="submit" disabled',html)
