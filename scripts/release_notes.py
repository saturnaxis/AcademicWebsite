"""Validate an accepted milestone and extract its completed changelog entry."""
import argparse
import re
from pathlib import Path


def release_notes(version, source_version, changelog):
    if not re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.00', version):
        raise ValueError('Expected milestone X.Y.00')
    if version != source_version.strip():
        raise ValueError('Requested milestone does not match VERSION')
    sections = re.split(r'(?m)^## ', changelog)[1:]
    matches = [s for s in sections if re.match(rf'v{re.escape(version)}(?:\s|$)', s)]
    if len(matches) != 1:
        raise ValueError('Expected exactly one milestone changelog entry')
    heading, _, body = matches[0].partition('\n')
    if re.search(r'in development|unreleased|draft', heading, re.I) or not body.strip():
        raise ValueError('Milestone changelog entry must be complete')
    return f'## {heading}\n{body.strip()}\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        notes = release_notes(args.version, Path('VERSION').read_text(), Path('CHANGELOG.md').read_text())
    except ValueError as exc:
        parser.error(str(exc))
    args.output.write_text(notes, encoding='utf-8')


if __name__ == '__main__':
    main()
