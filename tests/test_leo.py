import json, unittest
from scripts import build

class LeoTests(unittest.TestCase):
    def test_anchors_and_navigation(self):
        data=json.loads(build.read('data/leo-anchors.json'))
        stars={s['id']:s for s in data['stars']}
        self.assertEqual(len(stars),9)
        self.assertEqual({s['theme'] for s in stars.values() if s['theme']},{r.split('/')[1] for r in build.research_routes(build.load()[0])})
        self.assertEqual(stars['regulus']['role'],'center')
        self.assertGreater(stars['denebola']['ra_deg'],stars['algenubi']['ra_deg'])
        self.assertTrue(all(a in stars and b in stars for a,b in data['edges']))
        html=build.render('research')
        self.assertIn('id="leo-visualization"',html)
        self.assertIn('aria-labelledby="leo-title leo-desc"',html)
        self.assertIn('research-portrait.webp',html)
        self.assertNotIn('@@LEO_PREVIEW@@',html)
        for s in stars.values():
            if s['theme']: self.assertIn('href="'+s['theme']+'/"',html)
