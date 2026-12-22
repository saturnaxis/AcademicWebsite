#!/usr/bin/env python3
"""Bounded arXiv staging and disabled SciX probe; never promotes assets."""
import argparse
import hashlib
import json
import re
import tempfile
import urllib.request
from pathlib import Path
from scripts.figure_acquire import ROOT, MAX_ARCHIVE, acquire, require


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Redirect requires review')


def fetch(url, limit, headers=None):
    request = urllib.request.Request(url, headers=headers or {})
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=20) as response:
        require(response.status == 200, 'Unexpected HTTP status')
        data = response.read(limit + 1)
        require(len(data) <= limit, 'Response exceeds limit')
        return data


def stage(manifest, directory, transport=fetch):
    require(manifest.get('schema_version') == 1 and manifest.get('live_acquisition_enabled') is False, 'Review-only manifest required')
    entries = manifest['figures']
    require(len(entries) <= 20, 'Too many selected figures')
    failures = []
    for entry in entries:
        try:
            ident = entry['arxiv_id']
            require(re.fullmatch(r'\d{4}\.\d{5}v\d+', ident), 'Invalid arXiv identifier')
            require(entry['permission_status'] == 'pending_review', 'Unexpected approval state')
            url = 'https://arxiv.org/src/' + ident
            require(entry['source_url'] == url, 'Unexpected source URL')
            data = transport(url, MAX_ARCHIVE)
            require(len(data) <= MAX_ARCHIVE and hashlib.sha256(data).hexdigest() == entry['archive_sha256'], 'Archive checksum mismatch')
            (directory / ('arXiv-' + ident + '.tar.gz')).write_bytes(data)
        except Exception:
            failures.append(entry['publication_id'])
    return failures


def probe_request(bibcode):
    require(re.fullmatch(r'[A-Za-z0-9.&]{19}', bibcode), 'Reviewed bibcode required')
    from urllib.parse import quote
    return 'https://api.adsabs.harvard.edu/v1/resolver/' + quote(bibcode, safe='') + '/graphics'


def live_probe(*args, **kwargs):
    # No credential read, no network, no raw response logging until reviewed.
    raise RuntimeError('Live SciX graphics probe disabled')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    require(not output.is_relative_to(ROOT) and not ROOT.is_relative_to(output), 'Review output must be outside repository')
    manifest = json.loads((ROOT/'data/publication-figures.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        archives = Path(tmp)
        failures = stage(manifest, archives)
        report = acquire(manifest, archives, output)
    print(json.dumps([{'publication_id': r['publication_id'], 'status': r['status']} for r in report]))
    return int(bool(failures) or any(r['status'] != 'candidate' for r in report))


if __name__ == '__main__':
    raise SystemExit(main())
