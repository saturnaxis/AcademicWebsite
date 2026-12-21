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
        self.assertEqual(html.count('class="course-resource"'),11)
        self.assertEqual(sum(len(c['resources']) for c in courses.values()),4)
    def test_invalid_status(self):
        projects,_=build.load(); data=content.load(projects);data['courses'][0]['status']='current'
        with self.assertRaises(ValueError):content.validate(data,projects)

    def test_historical_institutions(self):
        projects,_=build.load(); data=content.load(projects); html=build.render('teaching')
        groups=list(dict.fromkeys(c['institution'] for c in data['courses']))
        self.assertEqual(groups,['East Texas A&M University','Valdosta State University','University of Nebraska at Kearney'])
        vsu=[c for c in data['courses'] if c['institution']==groups[1]]
        unk=[c for c in data['courses'] if c['institution']==groups[2]]
        self.assertEqual([c['code'] for c in vsu],['ASTR 1000','ASTR 1010K','ASTR 1020K','PHYS 2700','ASTR 3800','PHYS 3820','ASTR 4410','ASTR 3220'])
        self.assertEqual([c['title'] for c in unk],['Introductory Physics I & II for Health Science majors','Conceptual Physical Science','Introductory Astronomy'])
        self.assertTrue(all(c['status']=='taught' for c in vsu+unk))
        self.assertTrue(all('code' not in c for c in unk))
        self.assertIn('Assistant Professor · August 2021–May 2024',html)
        self.assertIn('Visiting Assistant Professor · August 2015–May 2016',html)
        self.assertEqual(html.count('Planned offering · Spring 2027'),1)
        self.assertNotIn('<h3> · ',html)
        for c in vsu+unk: self.assertIn('id="'+c['id']+'"',html)
