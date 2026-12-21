"""Classify accepted milestone versions for CI output."""
import re
from pathlib import Path

def milestone(version):
    version=version.strip()
    return version if re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.00',version) else ''

if __name__=='__main__':
    print('milestone='+milestone(Path('VERSION').read_text()))
