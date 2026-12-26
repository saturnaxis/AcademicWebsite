import json, re, unittest
from scripts import build
from scripts.content import study_href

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
        # Rings and lines cover the complete list, counted here from the two data files.
        papers=[set(p['themes']) for p in (*json.loads(build.read('data/publications.json')),*json.loads(build.read('data/papers.json'))) if p.get('kind')!='book']
        self.assertEqual(graph['publication_total'],len(papers)); self.assertEqual(len(graph['counts']),6)
        self.assertEqual(graph['counts'],{t:sum(t in p for p in papers) for t in graph['counts']})
        shared={(s['source'],s['target']):s['count'] for s in graph['shared']}; topics=sorted(graph['counts'])
        self.assertEqual(shared,{(a,b):n for a in topics for b in topics if a<b and (n:=sum({a,b}<=p for p in papers))})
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
            self.assertIn(len(detail['papers']),(2,3))  # Two until SciX has been read.
            self.assertNotIn(t,[p['id'] for p in detail['related']])
        self.assertEqual({p['id'] for p in graph['details']['solar-system-dynamics']['related']},{'habitability-climate'})
        self.assertEqual({p['id'] for p in graph['details']['circumstellar-planets']['related']},{'circumbinary-planets','exomoons','habitability-climate','multiplanet-dynamics'})
        html=build.render('research')
        for p in (p for d in graph['details'].values() for p in d['papers']):
            for kind in ('detail','preview'): self.assertEqual(html.count(f'<template id="paper-{kind}-{p["id"]}">'),1,p['id'])
        self.assertIn('id="leo-topic-content" hidden',build.render('research'))

    def test_research_explorer(self):
        """One closed disclosure lists every paper under each of its topics, before any script runs."""
        projects=build.load()[0]; content=build.load_content(projects); papers=content['publications']
        for p in papers: self.assertTrue(p['title'].startswith(build.short_title(p)))
        html=build.render('research'); self.assertEqual(html.count('<details id="research-explorer"><summary>'),1); self.assertNotIn('@@RESEARCH_EXPLORER@@',html)
        explorer=html[html.index('<details id="research-explorer">'):]; explorer=explorer[:explorer.index('</details>')]
        self.assertLess(html.index('id="leo-visualization"'),html.index('id="research-explorer"')); self.assertLess(html.index('id="research-explorer"'),html.index('id="research-resources"'))
        self.assertIn('id="explorer-controls" hidden',explorer); self.assertIn('id="explorer-connected" hidden',explorer)
        self.assertEqual(explorer.count(' selected>'),1)  # One topic, so the opened list stays short.
        lanes=explorer.split('<section class="explorer-lane" data-topic="')[1:]; leaves=[r for r in content['research'] if 'children' not in r]
        self.assertEqual([lane.split('"')[0] for lane in lanes],[r['id'] for r in leaves])
        for lane,topic in zip(lanes,leaves):
            self.assertIn(f'<h3><a href="{topic["id"]}/">',lane)
            expected=sorted((p for p in papers if topic['id'] in p['themes']),key=lambda p:(p['year'],p['id']))
            self.assertEqual(re.findall(r'data-paper="([^"]+)"',lane),[p['id'] for p in expected])
            self.assertEqual(re.findall(r'data-year="(\d+)"',lane),[str(y) for y in sorted({p['year'] for p in expected})])
            for p in expected: self.assertIn(f'<a href="{study_href(content,p,"../")}" data-paper="{p["id"]}">',lane)
        for retired in ('data-mode=','leo-alternative','leo-mode-graph'): self.assertNotIn(retired,html)
