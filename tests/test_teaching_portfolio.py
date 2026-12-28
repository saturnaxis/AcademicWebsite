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
        self.assertIn('Offered Spring 2027',html)
        self.assertNotIn('class="course-grid"',build.render('teaching/dashboard'))
        self.assertEqual(html.count('class="course-resource"'),10)
        self.assertEqual(sum(len(c['resources']) for c in courses.values()),10)
    def test_invalid_status(self):
        projects,_=build.load(); data=content.load(projects);data['courses'][0]['status']='current'
        with self.assertRaises(ValueError):content.validate(data,projects)

    def test_historical_institutions(self):
        projects,_=build.load(); data=content.load(projects); html=build.render('teaching')
        groups=list(dict.fromkeys(c['institution'] for c in data['courses']))
        self.assertEqual(groups,['East Texas A&M University','Valdosta State University','University of Nebraska at Kearney'])
        vsu=[c for c in data['courses'] if c['institution']==groups[1]]
        unk=[c for c in data['courses'] if c['institution']==groups[2]]
        self.assertEqual([c['code'] for c in vsu],['ASTR 1000','ASTR 1010K','ASTR 1020K','PHYS 2700','ASTR 3800','PHYS 3820','ASTR 4410','ASTR 3220','PHYS 4950'])
        self.assertEqual([c['title'] for c in unk],['General Physics I','General Physics II','Conceptual Physical Science','Astronomy'])
        self.assertTrue(all(c['status']=='taught' for c in vsu+unk))
        self.assertTrue(all(not c['resources'] and not c.get('resource_roles') for c in vsu+unk))
        self.assertTrue(all('intro-astro' not in c['resources'] for c in vsu+unk))
        self.assertEqual([c['code'] for c in unk],['PHYS 205','PHYS 206','PHYS 100','PHYS 210'])
        self.assertEqual(len(data['courses']),21)
        self.assertTrue(all(c.get('methods') for c in vsu+unk))
        self.assertNotIn('manuscript',vsu[-1]['description']+vsu[-1]['methods'])
        self.assertIn('class="unk-layout"',html)
        self.assertIn('Assistant Professor · August 2021–May 2024',html)
        self.assertIn('Visiting Assistant Professor · August 2015–May 2016',html)
        self.assertEqual(html.count('class="course-status">Offered Spring 2027<'),1)
        self.assertNotIn('<h3> · ',html)
        for c in vsu+unk: self.assertIn('id="'+c['id']+'"',html)

    def test_resource_roles(self):
        projects,_=build.load(); data=content.load(projects)
        html=build.render('teaching')
        for label in content.RESOURCE_ROLES.values(): self.assertIn(label,html)
        self.assertNotIn('Materials used in past classes may differ',html)
        for c in data['courses']:
            self.assertEqual(set(c['resources']),set(c.get('resource_roles',{})))
            if not c['id'].startswith('etamu-'): self.assertFalse(c['resources'] or c.get('resource_roles'))
        for roles in ({'college-physics':'unknown','lost-laboratory':'game'}, {'college-physics':'primary'}, {'college-physics':'game','lost-laboratory':'game'}):
            data['courses'][0].update(resources=['college-physics','lost-laboratory'],resource_roles=roles)
            with self.assertRaises(ValueError): content.validate(data,projects)

    def test_textbook_links(self):
        """A tile leads straight to the book of its course, and only to a book that the course is listed with as its own."""
        projects,_=build.load(); data=content.load(projects); html=build.render('teaching')
        catalog={p['id']:p for p in projects}; resources={r['id']:r for r in data['resources']}
        books={c['code']:catalog[resources[r]['project']] for c in data['courses'] for r,role in c.get('resource_roles',{}).items() if role=='primary'}
        self.assertEqual(set(books),{'PHYS 1401','PHYS 2425','PHYS 321','ASTR 120'})
        self.assertEqual(html.count('class="course-book"'),len(books))
        for course in data['courses']:
            tile=html.split(f'<article class="course-card" id="{course["id"]}">')[1].split('</article>')[0]
            book=books.get(course.get('code'))
            self.assertEqual('Open textbook' in tile,book is not None,course['id'])
            if book: self.assertIn(f'href="{book["homepage"]}" target="_blank" rel="noopener noreferrer" aria-label="Open textbook: {book["title"]} (opens in new tab)"',tile)

    def test_reference_diagnostics(self):
        projects,_=build.load()
        for refs, message in [(['missing-resource'], "unknown reference 'missing-resource'"), (['college-physics','college-physics'], "duplicate reference 'college-physics'"), ([{'id':'college-physics'}], 'reference must be a string')]:
            data=content.load(projects)
            course=data['courses'][0]
            course['resources']=refs
            with self.subTest(refs=refs), self.assertRaises(ValueError) as err:
                content.validate(data,projects)
            self.assertIn(course['id'],str(err.exception))
            self.assertIn(message,str(err.exception))

    def test_historical_cross_listing_rejected(self):
        projects,_=build.load()
        for institution in ('Valdosta State University','University of Nebraska at Kearney'):
            data=content.load(projects)
            course=next(c for c in data['courses'] if c['institution']==institution)
            course['resources']=['college-physics']
            course['resource_roles']={'college-physics':'related'}
            with self.subTest(institution=institution), self.assertRaisesRegex(ValueError,'project cross-listing prohibited'):
                content.validate(data,projects)

    def test_compact_course_details(self):
        projects,_=build.load(); data=content.load(projects); html=build.render('teaching')
        self.assertEqual(html.count('data-course-detail='),21)
        self.assertEqual(html.count('<template id="course-detail-'),21)
        for c in data['courses']:
            self.assertTrue(15<=len(c['summary'].split())<=25)
        data['courses'][0]['summary']='too short'
        with self.assertRaisesRegex(ValueError,'summary must contain'): content.validate(data,projects)
