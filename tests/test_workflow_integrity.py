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
        self.assertIn('run: python tests/ci_browser.py --tasks',pages)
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
        for workers in (1,2,4):
            with patch('ci_browser.subprocess.run', side_effect=lambda cmd, **kw: CompletedProcess(cmd, int(cmd[1].endswith('privacy_browser.py')), 'diagnostic')) as run, redirect_stdout(io.StringIO()) as output:
                self.assertEqual(execute([(n,[]) for n in FULL],workers),1)
                self.assertEqual(run.call_count,len(FULL))
                self.assertIn('wall_seconds',output.getvalue())

    def test_longest_first_preserves_tasks(self):
        from ci_browser import SECONDS, label, schedule, seconds, split
        for paths in (None, ['VERSION'], ['data/courses.json']):
            tasks=split(plan(paths)); ordered=schedule(tasks)
            self.assertCountEqual(ordered,tasks); self.assertEqual(schedule(list(reversed(tasks))),ordered)
            self.assertEqual([seconds(t) for t in ordered],sorted(map(seconds,tasks),reverse=True))
        # Every task of a full run has a measured time, and no time is left over from an earlier plan.
        self.assertEqual({label(t) for t in split(plan(None))},set(SECONDS)); self.assertTrue(all(v>0 for v in SECONDS.values()))
        self.assertEqual(schedule([('z',[]),('a',[])]), [('a',[]),('z',[])])

    def test_split_keeps_every_check(self):
        from ci_browser import split, BY_WIDTH, HTTP_PARTS
        from design_contract import THEMES, VIEWPORTS
        widths=[str(w) for w,_ in VIEWPORTS]; full=split(plan(None))
        self.assertEqual({n for n,_ in full},set(FULL)); self.assertEqual(HTTP_PARTS,(*(f'{t}-{g}' for t in THEMES for g in ('research','other')),'journeys'))
        self.assertEqual([a for n,a in full if n=='http_browser'],[['--width',w,'--part',part] for w in widths for part in HTTP_PARTS])
        for name in BY_WIDTH: self.assertEqual([a for n,a in full if n==name],[['--width',w] for w in widths])
        whole=('http_browser',*BY_WIDTH)
        self.assertEqual([t for t in full if t[0] not in whole],[t for t in plan(None) if t[0] not in whole])
        routine=split(plan(['VERSION']))
        self.assertEqual([a for n,a in routine if n=='http_browser'],[['--routine','--width',w,'--part',part] for w in ('1440','390') for part in HTTP_PARTS])
        source=(ROOT/'tests/http_browser.py').read_text(); self.assertIn("PARTS=(*(f'{theme}-{group}' for theme in THEMES for group in ('research','other')),'journeys')",source)
        for name in BY_WIDTH: self.assertIn('in VIEWPORTS_HERE:',(ROOT/f'tests/{name}.py').read_text())

    def test_every_task_goes_to_exactly_one_computer(self):
        import json, subprocess, sys
        from ci_browser import assigned, distribute, engine_tasks, seconds, split
        for paths in (None, ['VERSION'], ['data/courses.json']):
            for computers in (1,2,4,40):
                tasks=split(plan(paths)); shares=distribute(tasks,computers)
                self.assertTrue(0<len(shares)<=computers and all(shares)); self.assertCountEqual([t for share in shares for t in share],tasks)
        loads=[sum(map(seconds,share)) for share in distribute(split(plan(None)),4)]; self.assertLess(max(loads)-min(loads),30)
        # The printed plan is one workflow output, and a job accepts it as printed.
        import os
        environment={k:v for k,v in os.environ.items() if k not in ('EVENT','BEFORE')}
        line=subprocess.run([sys.executable,'tests/ci_browser.py','--full','--computers','4'],cwd=ROOT,env=environment,capture_output=True,text=True,check=True).stdout
        self.assertEqual(line.count('\n'),1); self.assertTrue(line.startswith('browser='))
        shares=json.loads(line[len('browser='):]); self.assertEqual([(s['number'],s['engine']) for s in shares],[(1,'chromium'),(2,'chromium'),(3,'chromium'),(4,'chromium'),(5,'firefox'),(6,'webkit')])
        self.assertCountEqual([t for s in shares[:4] for t in assigned(s['tasks'])],split(plan(None)))
        for share in shares[4:]: self.assertEqual(assigned(share['tasks']),engine_tasks(split(plan(None)),share['engine']))
        for wrong in ('[]','','[["unknown",[]]]','[["http_browser",[1]]]','{}'):
            with self.assertRaises(ValueError): assigned(wrong)

    def test_other_browsers(self):
        """Firefox and WebKit open every page and make every journey, except after changes that only need the routine checks."""
        from ci_browser import ENGINES, HTTP_PARTS, engine_tasks, split
        self.assertEqual(ENGINES,('firefox','webkit'))
        for engine in ENGINES:
            for paths in (None,['css/site.css'],['data/courses.json']):
                tasks=engine_tasks(split(plan(paths)),engine)
                self.assertTrue(all(n=='http_browser' and a[:2]==['--engine',engine] for n,a in tasks))
                self.assertEqual({a[-1].split('-')[-1] for _,a in tasks},{p.split('-')[-1] for p in HTTP_PARTS})
                self.assertEqual({(a[3],a[5]) for _,a in tasks if a[5]=='journeys'},{('1440','journeys'),('390','journeys')})
            self.assertEqual(engine_tasks(split(plan(['VERSION'])),engine),[])
        source=(ROOT/'tests/http_browser.py').read_text(); self.assertIn("choices=('chromium','firefox','webkit'),default='chromium'",source)

    def test_dependency_stages(self):
        pages=(ROOT/'.github/workflows/pages.yml').read_text(); browser=pages.split('\n  browser:\n')[1].split('\n  deploy:\n')[0]
        stages=['name: github-pages', 'tar -xf', 'name: Runner diagnostics',
                'python -m pip install -r requirements-browser.txt',
                'python -m playwright install-deps ${{ matrix.share.engine }}',
                'python -m playwright install ${{ matrix.share.engine }}', 'run: python tests/ci_browser.py --tasks "$TASKS"']
        offsets=[browser.index(stage) for stage in stages]
        self.assertEqual(offsets,sorted(offsets))
        self.assertNotIn('continue-on-error',pages)

    def test_main_checks_everything_before_deployment(self):
        # Uploads go straight to main, so its own job must cover the static preflight.
        pages=(ROOT/'.github/workflows/pages.yml').read_text()
        build,rest=pages.split('\n  browser:\n',1); browser,deploy=rest.split('\n  deploy:\n',1)
        steps=['node --check js/site.js','node --check js/leo.js','python scripts/media.py --required',
               'python scripts/build.py','python tests/check_design.py','python -m unittest discover',
               'run: python tests/ci_browser.py --computers 4','upload-pages-artifact']
        offsets=[build.index(step) for step in steps]
        self.assertEqual(offsets,sorted(offsets))
        # Every planned share runs, on the built files, and the site waits for all of them.
        self.assertIn('browser: ${{ steps.plan.outputs.browser }}',build)
        for required in ('needs: build\n','fail-fast: false','share: ${{ fromJSON(needs.build.outputs.browser) }}','TASKS: ${{ matrix.share.tasks }}','name: github-pages'): self.assertIn(required,browser)
        self.assertNotIn('scripts/build.py',browser); self.assertNotIn('secrets.',browser)
        self.assertIn('needs: [build, browser]',deploy.split('  save-citations:')[0])
        self.assertNotIn('always()',pages)
