"""Local/CI preflight; no deployment, no network installation, fail closed."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import hashlib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from preflight_contract import PAGES

def run_step(label, command, env=None):
    print(f'PRECHECK {label}: {command}',flush=True)
    subprocess.run(command,cwd=ROOT,env=env,check=True)
    print(f'PASS {label}',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--page',choices=PAGES,help='Optional focused real HTTP browser check')
    parser.add_argument('--full',action='store_true',help='All nine browser suites, four workers')
    args=parser.parse_args()
    print('VERSION:',(ROOT/'VERSION').read_text().strip(),flush=True)
    for script in sorted((ROOT/'js').glob('*.js')):
        run_step('JS syntax '+script.name,['node','--check',str(script)])
    run_step('media',[sys.executable,'scripts/media.py','--required'])
    run_step('build',[sys.executable,'scripts/build.py'])
    run_step('design compliance',[sys.executable,'tests/check_design.py'])
    env=dict(os.environ,ACADEMICWEBSITE_PREBUILT='1')
    run_step('unit tests',[sys.executable,'-m','unittest','discover','-s','tests'],env)
    for path in sorted((ROOT/'assets/media').rglob('*.mp4')):
        with path.open('rb') as src, (ROOT/'_site'/path.relative_to(ROOT)).open('rb') as dst:
            if hashlib.file_digest(src,'sha256').digest()!=hashlib.file_digest(dst,'sha256').digest():
                raise ValueError(f'Built media differs: {path}')
    if args.page is not None:
        run_step('focused browser',[sys.executable,'tests/http_browser.py','--page',args.page])
    if args.full:
        run_step('comprehensive browser',[sys.executable,'tests/ci_browser.py','--full','--workers','4'])
    if not args.full:
        print('Candidate only: comprehensive browser acceptance outstanding.',flush=True)

if __name__=='__main__': main()
