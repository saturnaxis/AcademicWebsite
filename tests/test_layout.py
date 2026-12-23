import unittest
from scripts import build

class LayoutTests(unittest.TestCase):
    def test_games_unified(self):
        html=build.render('games')
        self.assertEqual(html.count('class="catalog-group games-catalog"'),1)
        self.assertEqual(html.count('class="project-grid"'),1)
        projects,_=build.load()
        for project in projects:
            if project['category']=='games':
                self.assertIn('data-launch="'+project['id']+'"',html)
                self.assertIn(project['group'],html)
    def test_other_groups_retained(self):
        for page in ('research',):
            self.assertEqual(build.render(page).count('class="catalog-group"'),len(build.GROUPS[build.PAGE_CATEGORIES[page]]))

    def test_teaching_groups(self):
        self.assertEqual(build.render("teaching/dashboard").count('class="catalog-group"'),5)

    def test_research_direct_navigation_precedes_interactive(self):
        from scripts.build import load_content
        html=build.render('research')
        start=html.index('id="research-themes"')
        end=html.index('id="research-constellation"')
        self.assertLess(start,end)
        projects,_=build.load()
        themes=[r for r in load_content(projects)['research'] if 'children' not in r]
        self.assertEqual(len(themes),6)
        for theme in themes:
            ident=theme['id']
            self.assertIn('id="theme-'+ident+'"',html[start:end])
            self.assertIn('href="'+ident+'/"',html[start:end])

    def test_research_optimization_static_contract(self):
        html=build.render('research')
        self.assertEqual(html.count('id="leo-glance" hidden'),1)
        self.assertEqual(html.count('id="leo-populated-only"'),1)
        self.assertIn('id="leo-mode-instruction"',html)
        self.assertIn('href="#research-constellation"',html)
        self.assertIn('href="#research-resources"',html)
        self.assertIn('id="research-resources"',html)
        self.assertEqual(html.count('class="project-card" data-category="research"'),8)
        for route in build.research_routes(build.load()[0]):
            leaf=build.render(route)
            self.assertIn('href="../#research-constellation"',leaf)
            self.assertIn('href="../#research-resources"',leaf)
            self.assertIn('aria-label="Research themes"',leaf)
        css=build.read('css/site.css')
        self.assertIn('.research-layout .theme-postcards,#leo-topic-content ul:has(.scientific-postcard){grid-template-columns:repeat(2,minmax(0,1fr))',css)
