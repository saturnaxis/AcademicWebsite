import os
from pathlib import Path
from html.parser import HTMLParser
import unittest
from urllib.parse import urljoin
from scripts.build import build, load, research_routes
ROOT=Path(__file__).resolve().parents[1]
class Navigation(HTMLParser):
    def __init__(self,html):
        super().__init__();self.main=0;self.inside=False;self.links=[];self.feed(html)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='nav':
            self.inside=a.get('aria-label')=='Main navigation'
            self.main+=int(self.inside)
        if tag=='a' and self.inside:self.links.append(a.get('href'))
    def handle_endtag(self,tag):
        if tag=='nav':self.inside=False
class HTTPSelectors(unittest.TestCase):
    def test_primary_navigation_on_all_pages(self):
        if os.environ.get('ACADEMICWEBSITE_PREBUILT')!='1': build(ROOT/'_site')
        base='https://example.test/AcademicWebsite/'
        targets=['index.html','teaching/','research/','publications/','games/','about/']
        for route in ('',*targets[1:],'teaching/dashboard/',*(r+'/' for r in research_routes(load()[0]))):
            with self.subTest(route=route):
                nav=Navigation((ROOT/'_site'/route/'index.html').read_text())
                self.assertEqual(nav.main,1)
                self.assertEqual([urljoin(base+route,x) for x in nav.links],[base+x for x in targets])

    def test_course_browser_contract(self):
        from course_contract import course_groups, course_columns
        from scripts import build as builder, content
        projects,_=builder.load()
        data=content.load(projects)
        groups=course_groups()
        self.assertEqual(list(map(len,groups.values())),[8,9,4])
        self.assertEqual([i for ids in groups.values() for i in ids],[c['id'] for c in data['courses']])
        html=builder.render('teaching')
        class Cards(HTMLParser):
            def __init__(self):
                super().__init__(); self.ids=[]
            def handle_starttag(self,tag,attrs):
                a=dict(attrs)
                if 'course-card' in a.get('class','').split(): self.ids.append(a['id'])
        parser=Cards();parser.feed(html)
        self.assertEqual(parser.ids,[i for ids in groups.values() for i in ids])
        for institution in groups:
            for width in (1440,768,390,320):
                self.assertEqual(course_columns(institution,width),1 if institution.startswith('University of Nebraska') or width<=600 else 2)
        for name in ('http_browser.py','unk_browser.py'):
            self.assertIn('course_groups()', (ROOT/'tests'/name).read_text())

    def test_http_runner_dispatches_research_without_script_injection(self):
        # Execute the real orchestration with a mocked browser, not a network.
        from unittest.mock import MagicMock, patch, call
        # Load a private module instance with a scoped dependency stub. The
        # real browser runner still imports real Playwright in its own process.
        import importlib.util
        import sys
        from types import ModuleType
        package = ModuleType('playwright')
        package.__path__ = []
        api = ModuleType('playwright.sync_api')
        api.sync_playwright = MagicMock()
        api.expect = MagicMock()
        package.sync_api = api
        spec = importlib.util.spec_from_file_location('_http_runner_contract', ROOT/'tests/http_browser.py')
        http = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {'playwright': package, 'playwright.sync_api': api}):
            spec.loader.exec_module(http)
        base = 'http://127.0.0.1:12345/AcademicWebsite/'
        with patch.object(http, 'sync_playwright') as playwright, \
             patch.object(http, 'choose_theme'), patch.object(http, 'start_trace'), \
             patch.object(http, 'finish_trace'), patch.object(http, 'check_page') as check, \
             patch.object(http, 'check_player_referrer') as player, \
             patch.object(http, 'check_folds') as folds, \
             patch.object(http, 'verify_contact_delivery') as contact, \
             patch.object(http, 'verify_analytics') as analytics, \
             patch.object(http, 'verify_one_look') as look, \
             patch.object(http, 'verify_bands') as bands, \
             patch.object(http, 'check_games_elsewhere') as games, \
             patch.object(http, 'check_publications_elsewhere') as publications, \
             patch.object(http, 'check_study_links') as studies, \
             patch.object(http, 'check_records') as records, \
             patch.object(http, 'check_steady_and_print') as steady, \
             patch.object(http, 'check_talk_player') as talks, \
             patch.object(http, 'check_missing_page') as missing, \
             patch.object(http, 'check_explorer_journey') as explorer, \
             patch.object(http, 'check_research') as leaf:
            browser = playwright.return_value.__enter__.return_value.chromium.launch.return_value
            page = browser.new_context.return_value.new_page.return_value
            fresh = browser.new_context
            http.run(base, ((1440, 900), (390, 844)))
            # Analytics is tried with a visitor who has not turned it off.
            self.assertEqual(analytics.call_args_list, [call(fresh, base, 1440, 900), call(fresh, base, 390, 844)])
            self.assertEqual(studies.call_args_list, [call(browser, base, 1440, 900), call(browser, base, 390, 844)])
            self.assertEqual(explorer.call_args_list, studies.call_args_list)
            self.assertEqual(talks.call_args_list, studies.call_args_list)
            self.assertEqual(steady.call_args_list, studies.call_args_list)
            self.assertEqual(missing.call_args_list, studies.call_args_list)
            self.assertEqual(contact.call_args_list, studies.call_args_list)
            player.assert_called_once_with(browser, base, 390, 844)
            folds.assert_called_once_with(browser, base)
            games.assert_called_once_with(browser, base)
            publications.assert_called_once_with(browser, base)
            expected = [call(page, base, name, width, theme)
                        for width in (1440, 390) for theme in ('light', 'dark')
                        for name in http.PAGES]
            self.assertEqual(records.call_args_list, [c for c in expected if c.args[2] in http.RECORD_ROUTES])
            self.assertEqual(records.call_count, 12)
            self.assertEqual(check.call_args_list, [c for c in expected if c.args[2] not in http.RECORD_ROUTES])
            self.assertEqual(leaf.call_args_list, [call(page, base, name, theme)
                for width in (1440, 390) for theme in ('light', 'dark')
                for name in http.research_cases(width, theme)])
            self.assertEqual(leaf.call_count, 12)
            # Every page is measured, whichever check follows.
            self.assertEqual(look.call_args_list, [call(page, name, width, theme) for width in (1440, 390) for theme in ('light', 'dark')
                for name in (*http.PAGES, *http.research_cases(width, theme))])
            self.assertEqual(bands.call_count, look.call_count)
            page.add_script_tag.assert_not_called()
            self.assertEqual(page.goto.call_count, 58)
