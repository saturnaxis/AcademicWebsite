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

    def test_progressive_enhancement(self):
        html=build.render('research')
        self.assertIn('src="../js/leo.js"',html)
        self.assertIn('id="leo-controls" hidden',html)
        self.assertIn('aria-live="polite"',html)
        self.assertEqual(html.count('data-leo-star='),9)
        self.assertNotIn('@@LEO_DATA@@',html)
        self.assertNotIn('leo.js',build.render('teaching'))

    def test_graph_and_local_dependency(self):
        graph=build.leo_graph(build.load()[0])
        self.assertEqual(graph['publication_total'],4)
        self.assertEqual(graph['counts']['exomoons'],3)
        self.assertEqual(graph['counts']['circumstellar-planets'],2)
        self.assertEqual(graph['counts']['solar-system-dynamics'],0)
        self.assertEqual(graph['shared'],[{'source':'circumstellar-planets','target':'exomoons','count':1}])
        html=build.render('research')
        self.assertLess(html.index('src="../js/vendor/d3.min.js"'),html.index('src="../js/leo.js"'))
        self.assertIn('v7.9.0',build.read('js/vendor/d3.min.js')[:100])
        self.assertIn('Permission to use',build.read('js/vendor/d3-LICENSE.txt'))
        self.assertNotIn('d3.min.js',build.render('games'))
        self.assertIn('wizard-portrait.webp',build.render('games'))
