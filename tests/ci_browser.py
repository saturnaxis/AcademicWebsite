"""Fail-closed browser tier selection; every suite remains available at milestones."""
import os
import subprocess
import sys
import re
from pathlib import Path
FULL = ('responsive_injected','unk_browser','theme_browser','header_browser','footer_browser','activity_browser','http_browser','dialog_injected','privacy_browser')
CORE = ('http_browser','privacy_browser','unk_browser')

# Successful hosted run of commit d738913 (v0.3.03.14.10), seconds per full suite.
SUITE_SECONDS = {'http_browser':214.05, 'footer_browser':126.62,
                 'responsive_injected':105.43, 'header_browser':42.29,
                 'theme_browser':40.77, 'activity_browser':13.24,
                 'dialog_injected':4.30, 'unk_browser':3.73, 'privacy_browser':1.54}

def schedule(tasks):
    """Longest measured suite first; stable name tie-break, unknowns last."""
    def order(task):
        name, args = task
        seconds = SUITE_SECONDS.get(name, 0)
        if '--width' in args:
            seconds /= 4  # One of four viewports, which take similar time.
        return -seconds, name
    return sorted(tasks, key=order)

def split_http(tasks):
    """Run the HTTP suite as one process per viewport; together they cover the same checks."""
    from preflight_contract import VIEWPORTS
    result = []
    for name, args in tasks:
        if name == 'http_browser':
            widths = [w for w, _ in VIEWPORTS if '--routine' not in args or w in (1440, 390)]
            result.extend((name, [*args, '--width', str(w)]) for w in widths)
        else:
            result.append((name, args))
    return result

def plan(paths, full=False):
    if full or paths is None:
        return [(name, []) for name in FULL]
    # Shared implementation and test infrastructure can affect every page.
    shared = any(p.startswith(('css/','js/','scripts/','tests/','.github/')) or p in ('index.template.html','requirements-browser.txt') for p in paths)
    if shared:
        return [(name, []) for name in FULL]
    extra = set()
    for p in paths:
        if p.startswith(('data/','sections/','assets/')):
            extra.update(('activity_browser','dialog_injected','responsive_injected'))
        elif not (p.startswith('Design/') or p in ('VERSION','CHANGELOG.md','README.md','.gitignore')):
            return [(name, []) for name in FULL]
    return [(name, ['--routine'] if name=='http_browser' and not extra else []) for name in FULL if name in CORE or name in extra]

def changed_paths():
    before=os.environ.get('BEFORE','')
    if os.environ.get('EVENT')!='push' or not re.fullmatch(r'[0-9a-f]{40}',before) or set(before)=={'0'}:
        return None
    try:
        return subprocess.check_output(['git','diff','--no-renames','--name-only','-z',before,'HEAD'],stderr=subprocess.STDOUT).decode().split('\0')[:-1]
    except (subprocess.CalledProcessError,UnicodeError):
        return None

def execute(tasks, workers=4):
    from concurrent.futures import ThreadPoolExecutor
    from time import monotonic
    import json
    root = Path(__file__).resolve().parents[1]
    started = monotonic()
    def run(task):
        name, args = task
        start = monotonic()
        result = subprocess.run([sys.executable, str(root/'tests'/(name+'.py')), *args], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
        return name, result.returncode, round(monotonic()-start,2), result.stdout
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        ordered = schedule(tasks)
        for (_, args), (name, code, seconds, output) in zip(ordered, pool.map(run, ordered)):
            name = ' '.join((name, *args))
            print(f'::group::{name} ({seconds}s, exit {code})', flush=True)
            print(output, flush=True)
            print('::endgroup::', flush=True)
            results.append(dict(suite=name, seconds=seconds, exit_code=code))
    report = dict(workers=workers, wall_seconds=round(monotonic()-started,2), suites=results)
    print(json.dumps(report, indent=2), flush=True)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as out:
            out.write(f"\n### Browser verification ({workers} workers, {report['wall_seconds']}s wall time)\n\n| Suite | Seconds | Exit |\n|---|---:|---:|\n")
            for r in results:
                out.write(f"| {r['suite']} | {r['seconds']} | {r['exit_code']} |\n")
    return int(any(r['exit_code'] != 0 for r in results))

if __name__=='__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true')
    parser.add_argument('--workers', type=int, choices=(1,2,3,4), default=4)
    args = parser.parse_args()
    full=args.full or bool(os.environ.get('MILESTONE')) or os.environ.get('FULL','').lower()=='true'
    tasks=split_http(plan(changed_paths(),full))
    print('Browser plan:', schedule(tasks), flush=True)
    sys.exit(execute(tasks,args.workers))
