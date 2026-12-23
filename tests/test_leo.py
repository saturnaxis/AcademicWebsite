import json, unittest
from scripts import build
from scripts.publication_merge import scix_url, scholarly_links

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
        self.assertIn('wizard-portrait.webp',html)
        self.assertIn('research-portrait.webp',build.render('research/circumbinary-planets'))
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
        self.assertEqual(graph['publication_total'],17)
        self.assertEqual(graph['counts'],{'exomoons':6,'circumstellar-planets':8,'circumbinary-planets':2,'habitability-climate':2,'multiplanet-dynamics':2,'solar-system-dynamics':2})
        shared={(s['source'],s['target']):s['count'] for s in graph['shared']}
        self.assertEqual(shared,{('circumstellar-planets','exomoons'):2,('circumstellar-planets','habitability-climate'):1,('circumstellar-planets','multiplanet-dynamics'):1,('habitability-climate','solar-system-dynamics'):1})
        self.assertEqual(len(shared),len(graph['shared']))
        html=build.render('research')
        self.assertLess(html.index('src="../js/vendor/d3.min.js"'),html.index('src="../js/leo.js"'))
        self.assertIn('v7.9.0',build.read('js/vendor/d3.min.js')[:100])
        self.assertIn('Permission to use',build.read('js/vendor/d3-LICENSE.txt'))
        self.assertNotIn('d3.min.js',build.render('games'))
        self.assertNotIn('wizard-portrait.webp',build.render('games'))

    def test_contextual_details(self):
        projects=build.load()[0]
        graph=build.leo_graph(projects)
        content=build.load_content(projects)
        catalog={p['id']:p for p in projects}
        for r in content['research']:
            if 'children' in r: continue
            t=r['id']; detail=graph['details'][t]
            self.assertEqual(detail['overview'],r['overview'])
            for key in ('projects','references'):
                self.assertEqual([p['id'] for p in detail[key]],r.get(key,[]))
                for p in detail[key]: self.assertEqual(p['href'],catalog[p['id']]['homepage'] or catalog[p['id']]['repo'])
            self.assertEqual({p['id'] for p in detail['papers']},{p['id'] for p in content['publications'] if t in p['themes']})
            self.assertEqual(len(detail['papers']),graph['counts'][t])
            self.assertNotIn(t,[p['id'] for p in detail['related']])
        self.assertEqual({p['id'] for p in graph['details']['solar-system-dynamics']['related']},{'habitability-climate'})
        self.assertEqual({p['id'] for p in graph['details']['circumstellar-planets']['related']},{'circumbinary-planets','exomoons','habitability-climate','multiplanet-dynamics'})
        self.assertIn('id="leo-topic-content" hidden',build.render('research'))

    def test_optional_modes(self):
        projects=build.load()[0]
        graph=build.leo_graph(projects)
        papers=build.load_content(projects)['publications']
        self.assertEqual(graph['years'],sorted({p['year'] for p in papers}))
        self.assertEqual(len(graph['papers']),len(papers))
        for p in papers:
            node=next(n for n in graph['papers'] if n['id']==p['id'])
            self.assertEqual(node['themes'],sorted(set(p['themes']) & set(graph['counts'])))
            self.assertEqual(node['year'],p['year'])
            self.assertEqual(node['authors'],p['authors'])
            self.assertEqual(node['summary'],p['summary']['about'])
            self.assertEqual(node['result'],p['result'])
            self.assertEqual(node['links'],scholarly_links(p))
            self.assertEqual(node['href'],scix_url(p.get('bibcode')))
        html=build.render('research')
        self.assertIn('id="leo-modes" hidden',html)
        self.assertIn('id="leo-alternative" hidden',html)
        self.assertIn('data-mode="constellation" aria-pressed="true"',html)
