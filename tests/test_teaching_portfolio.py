import unittest
from scripts import build, content
class TeachingPortfolioTests(unittest.TestCase):
    def test_courses_and_resources(self):
        projects,_=build.load(); data=content.load(projects)
        courses={c['code']:c for c in data['courses'] if c['institution']=='East Texas A&M University'}
        self.assertEqual(set(courses),{'PHYS 1401','PHYS 2425','PHYS 321','PHYS 401','ASTR 120','ASTR 1303','ASTR 1304','PHYS 501'})
        self.assertEqual(courses['PHYS 321']['status'],'planned')
        self.assertTrue(all(c['status']=='taught' for k,c in courses.items() if k!='PHYS 321'))
        html=build.render('teaching')
        for c in courses.values(): self.assertIn('id="'+c['id']+'"',html)
        self.assertIn('Planned offering · Spring 2027',html)
        self.assertNotIn('class="course-grid"',build.render('teaching/dashboard'))
        self.assertEqual(html.count('class="course-resource"'),4)
    def test_invalid_status(self):
        projects,_=build.load(); data=content.load(projects);data['courses'][0]['status']='current'
        with self.assertRaises(ValueError):content.validate(data,projects)
