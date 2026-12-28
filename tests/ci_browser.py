"""Fail-closed browser tier selection; every suite remains available at milestones."""
import os
import subprocess
import sys
import re
from pathlib import Path
FULL = ('responsive_injected','unk_browser','theme_browser','header_browser','footer_browser','activity_browser','http_browser','dialog_injected','privacy_browser')
CORE = ('http_browser','privacy_browser','unk_browser')
HTTP_PARTS = ('light-research','light-other','dark-research','dark-other','journeys')
BY_WIDTH = ('responsive_injected','footer_browser')
# Chromium runs everything. Firefox and WebKit, the engine of Safari, open every page once and make every journey
# on a wide window and on a phone, each browser on a computer of its own.
ENGINES = ('firefox','webkit')
ENGINE_PARTS = (('1440','light-other'),('390','dark-other'),('390','dark-research'),('1440','journeys'),('390','journeys'))

# Seconds of each task with four workers, measured on December 26, 2026 outside GitHub.
# They only order and distribute the work.
SECONDS = {
    'http_browser --width 1440 --part light-research': 81.5,
    'http_browser --width 768 --part light-other': 79.7,
    'http_browser --width 390 --part dark-research': 78.5,
    'http_browser --width 390 --part light-other': 78.0,
    'http_browser --width 390 --part dark-other': 77.9,
    'http_browser --width 320 --part dark-other': 77.7,
    'http_browser --width 320 --part light-other': 76.3,
    'http_browser --width 1440 --part light-other': 75.9,
    'http_browser --width 1440 --part dark-other': 73.6,
    'responsive_injected --width 1440': 72.9,
    'http_browser --width 768 --part dark-other': 72.3,
    'responsive_injected --width 390': 71.7,
    'responsive_injected --width 320': 68.9,
    'responsive_injected --width 768': 57.1,
    'header_browser': 55.8,
    'http_browser --width 1440 --part dark-research': 52.4,
    'http_browser --width 390 --part light-research': 52.0,
    'footer_browser --width 320': 45.8,
    'footer_browser --width 390': 42.9,
    'http_browser --width 320 --part dark-research': 40.4,
    'http_browser --width 320 --part light-research': 38.6,
    'footer_browser --width 768': 38.5,
    'footer_browser --width 1440': 37.6,
    'http_browser --width 768 --part light-research': 37.2,
    'theme_browser': 35.7,
    'http_browser --width 768 --part dark-research': 34.8,
    'activity_browser': 28.9,
    'http_browser --width 390 --part journeys': 15.7,
    'http_browser --width 1440 --part journeys': 12.9,
    'http_browser --width 320 --part journeys': 11.4,
    'http_browser --width 768 --part journeys': 10.8,
    'dialog_injected': 7.1,
    'unk_browser': 7.1,
    'privacy_browser': 1.6,
}

def label(task):
    name, args = task
    return ' '.join((name, *(a for a in args if a != '--routine')))

def seconds(task):
    """Unknown tasks count as short, and run anyway."""
    return SECONDS.get(label(task), 0)

def schedule(tasks):
    """Longest measured task first; stable name tie-break, unknowns last."""
    return sorted(tasks, key=lambda task: (-seconds(task), label(task)))

def split(tasks):
    """Run the long suites as one process per screen size, and the HTTP suite also per theme,
    with Research apart from the other pages, and its journeys. Together they cover the same checks."""
    from preflight_contract import VIEWPORTS
    result = []
    for name, args in tasks:
        widths = [w for w, _ in VIEWPORTS if '--routine' not in args or w in (1440, 390)]
        if name == 'http_browser':
            result.extend((name, [*args, '--width', str(w), '--part', part]) for w in widths for part in HTTP_PARTS)
        elif name in BY_WIDTH:
            result.extend((name, [*args, '--width', str(w)]) for w in widths)
        else:
            result.append((name, args))
    return result

def engine_tasks(tasks, engine):
    """What another browser repeats of a plan: nothing when the plan is only the routine one."""
    complete = any(name == 'http_browser' and '--routine' not in args for name, args in tasks)
    return [('http_browser', ['--engine', engine, '--width', w, '--part', part]) for w, part in ENGINE_PARTS] if complete else []

def distribute(tasks, computers):
    """Give each task, longest first, to the computer with the least work. Every task goes to exactly one."""
    shares = [[] for _ in range(computers)]
    for task in schedule(tasks):
        min(shares, key=lambda share: (sum(map(seconds, share)), len(share))).append(task)
    return [share for share in shares if share]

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

def assigned(text):
    """The tasks another job planned. Anything but a non-empty list of known suites stops the job."""
    import json
    tasks = [(name, args) for name, args in json.loads(text)]
    if not tasks or any(name not in FULL or not all(isinstance(a, str) for a in args) for name, args in tasks):
        raise ValueError('Invalid browser tasks')
    return tasks

if __name__=='__main__':
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true')
    parser.add_argument('--workers', type=int, choices=(1,2,3,4), default=4)
    parser.add_argument('--computers', type=int, help='Only print the plan for this many computers, as a workflow output')
    parser.add_argument('--tasks', help='Run these tasks of a printed plan')
    parser.add_argument('--engine', choices=ENGINES, help='Run the checks of this browser instead of those of Chromium')
    args = parser.parse_args()
    if args.tasks is not None:
        sys.exit(execute(assigned(args.tasks),args.workers))
    full=args.full or bool(os.environ.get('MILESTONE')) or os.environ.get('FULL','').lower()=='true'
    tasks=split(plan(changed_paths(),full))
    if args.computers:
        shares=[('chromium',share) for share in distribute(tasks,args.computers)]
        shares+=[(engine,share) for engine in ENGINES if (share:=engine_tasks(tasks,engine))]
        print('browser='+json.dumps([dict(number=i,engine=engine,tasks=json.dumps(share)) for i,(engine,share) in enumerate(shares,1)]))
        sys.exit()
    if args.engine: tasks=engine_tasks(split(plan(None)),args.engine)
    print('Browser plan:', schedule(tasks), flush=True)
    sys.exit(execute(tasks,args.workers))
