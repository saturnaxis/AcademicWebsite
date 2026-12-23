from pathlib import Path
import re
import unittest
from ci_browser import FULL, CORE, plan
ROOT=Path(__file__).resolve().parents[1]
class WorkflowIntegrity(unittest.TestCase):
    def test_browser_gates(self):
        expected={'responsive_injected','unk_browser','theme_browser','header_browser','footer_browser','activity_browser','http_browser','dialog_injected','privacy_browser'}
        self.assertEqual(set(FULL),expected)
        self.assertEqual(len(FULL),len(expected))
        for paths in (None,['css/site.css'],['tests/http_browser.py'],['unknown']):
            self.assertEqual(plan(paths),[(n,[]) for n in FULL])
        self.assertEqual(plan(['VERSION'],True),[(n,[]) for n in FULL])
        self.assertEqual(set(n for n,a in plan(['VERSION'])),set(CORE))
        self.assertIn(('http_browser',['--routine']),plan(['VERSION']))
        self.assertIn(('http_browser',[]),plan(['data/courses.json']))
        self.assertIn(('dialog_injected',[]),plan(['data/projects.json']))
        pages=(ROOT/'.github/workflows/pages.yml').read_text()
        release=(ROOT/'.github/workflows/release.yml').read_text()
        self.assertIn('run: python tests/ci_browser.py',pages)
        self.assertIn('MILESTONE: ${{ steps.classify.outputs.milestone }}',pages)
        self.assertIn('needs: [build, deploy]',pages)
        self.assertIn('verified_by_pages: true',pages)
        self.assertIn("needs.verify.result == 'success'",release)
        self.assertIn("inputs.commit == github.sha",release)
        self.assertIn("github.event_name == 'push'",release)
        gate=release.split('name: Browser regression gate\n        run: |\n',1)[1].split('      - name:',1)[0]
        self.assertEqual(set(re.findall(r'python tests/(\w+)\.py',gate)),expected)
        for text in (pages,release):
            self.assertTrue(all(x=='ubuntu-24.04' for x in re.findall(r'runs-on: (\S+)',text)))

    def test_parallel_gate_preserves_failures(self):
        from ci_browser import execute
        from unittest.mock import patch
        from subprocess import CompletedProcess
        import io
        from contextlib import redirect_stdout
        for workers in (1,2):
            with patch('ci_browser.subprocess.run', side_effect=lambda cmd, **kw: CompletedProcess(cmd, int(cmd[1].endswith('privacy_browser.py')), 'diagnostic')) as run, redirect_stdout(io.StringIO()) as output:
                self.assertEqual(execute([(n,[]) for n in FULL],workers),1)
                self.assertEqual(run.call_count,len(FULL))
                self.assertIn('wall_seconds',output.getvalue())

    def test_longest_first_preserves_tasks(self):
        from ci_browser import schedule, SUITE_SECONDS
        self.assertEqual(set(SUITE_SECONDS), set(FULL))
        tasks=plan(None)
        ordered=schedule(tasks)
        self.assertCountEqual(ordered,tasks)
        self.assertEqual([n for n,a in ordered], ['footer_browser','http_browser','responsive_injected','header_browser','theme_browser','activity_browser','unk_browser','dialog_injected','privacy_browser'])
        self.assertEqual(schedule(list(reversed(tasks))),ordered)
        for paths in (['VERSION'], ['data/courses.json']):
            self.assertCountEqual(schedule(plan(paths)),plan(paths))
        self.assertEqual(schedule([('z',[]),('a',[])]), [('a',[]),('z',[])])

    def test_dependency_stages(self):
        pages=(ROOT/'.github/workflows/pages.yml').read_text()
        stages=['python -m unittest discover', 'name: Runner diagnostics',
                'python -m pip install -r requirements-browser.txt',
                'python -m playwright install-deps chromium',
                'python -m playwright install chromium', 'run: python tests/ci_browser.py']
        offsets=[pages.index(stage) for stage in stages]
        self.assertEqual(offsets,sorted(offsets))
        self.assertNotIn('continue-on-error',pages)

    def test_main_checks_everything_before_deployment(self):
        # Uploads go straight to main, so its own job must cover the static preflight.
        pages=(ROOT/'.github/workflows/pages.yml').read_text()
        build,deploy=pages.split('\n  deploy:\n',1)
        steps=['node --check js/site.js','node --check js/leo.js','python scripts/media.py --required',
               'python scripts/build.py','python tests/check_design.py','python -m unittest discover',
               'run: python tests/ci_browser.py','upload-pages-artifact']
        offsets=[build.index(step) for step in steps]
        self.assertEqual(offsets,sorted(offsets))
        self.assertIn("needs: build",deploy.split('  milestone:')[0])
        self.assertNotIn('always()',deploy)
