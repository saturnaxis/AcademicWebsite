"""Fail-closed browser tier selection; every suite remains available at milestones."""
import os
import subprocess
import sys
import re
from pathlib import Path
FULL = ('responsive_injected','unk_browser','theme_browser','header_browser','footer_browser','activity_browser','http_browser','dialog_injected','privacy_browser')
CORE = ('http_browser','privacy_browser','unk_browser')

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

if __name__=='__main__':
    full=bool(os.environ.get('MILESTONE')) or os.environ.get('FULL','').lower()=='true'
    for name,args in plan(changed_paths(),full):
        print('Browser gate:',name,*args,flush=True)
        subprocess.run([sys.executable,str(Path(__file__).parent/(name+'.py')),*args],check=True)
