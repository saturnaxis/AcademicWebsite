"""Read the owner's citations and h-index on Google Scholar, through SerpApi, into data/scholar-metrics.json.

    SERPAPI_KEY=... python -m scripts.scholar_metrics

SerpApi is asked while the file holds numbers copied by hand, and then by the monthly run
only. The key comes only from the environment. Without a key, or after an outage or an
answer that fails a check, the saved numbers and their date stay, so this step never
blocks a deployment. Messages are fixed text: SerpApi takes the key in the address, so
no address, header or answer is printed.
"""
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import Request, build_opener

from scripts.papers import SCHOLAR, folded, validate_scholar
from scripts.scix_citations import NoRedirect, SyncError, report, require

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://serpapi.com/search'
TIMEOUT = 60          # seconds for one request; SerpApi reads the profile while we wait
MAX_BYTES = 2_000_000
UNEXPECTED = 'the answer was not in the expected form'

def ask(key, author, base=BASE, sleep=time.sleep):
    """One JSON answer. A failing server is asked once more; SerpApi does not charge for failed searches."""
    require(re.fullmatch(r'[A-Za-z0-9]{20,200}', key), 'the key is not usable')
    address = base+'?'+urlencode({'engine': 'google_scholar_author', 'author_id': author, 'hl': 'en', 'api_key': key})
    opener = build_opener(NoRedirect)
    for attempt in range(2):
        try:
            with opener.open(Request(address, headers={'Accept': 'application/json', 'User-Agent': 'static-site-build'}), timeout=TIMEOUT) as response:
                body = response.read(MAX_BYTES+1)
            require(len(body) <= MAX_BYTES, 'the answer was too large')
            body = json.loads(body)
            require(isinstance(body, dict), UNEXPECTED)
            return body
        except HTTPError as error:
            status = error.code
            error.close()
            require(status not in (401, 403), 'SerpApi refused the key')
            require(status != 429, 'the SerpApi account has no searches left for now')
            require(status >= 500, 'SerpApi rejected the request')
        except (URLError, OSError): pass
        except ValueError: raise SyncError(UNEXPECTED) from None
        if attempt == 0: sleep(5)
    raise SyncError('SerpApi could not be reached')

def numbers(body, author, saved, today):
    """The two totals, if they are of this profile and believable."""
    part = lambda value, name, kind: value.get(name) if isinstance(value.get(name), kind) else kind()
    require(part(body, 'search_metadata', dict).get('status') == 'Success', 'Google Scholar did not answer')
    require(part(body, 'search_parameters', dict).get('author_id') == author and 'quarles' in folded(part(part(body, 'author', dict), 'name', str)), 'the answer was about another profile')
    table = {}
    for row in part(part(body, 'cited_by', dict), 'table', list):
        for name, value in (row.items() if isinstance(row, dict) else ()):
            if isinstance(value, dict): table[name] = value.get('all')
    try: found = validate_scholar({'source': 'SerpApi', 'retrieved': today, 'citations': table.get('citations'), 'h': table.get('h_index')})
    except ValueError: raise SyncError(UNEXPECTED) from None
    # Google Scholar may drop a few citations, but not many at once.
    require(found['citations'] >= .8*saved['citations'] and found['h'] >= .8*saved['h'], 'the numbers are much lower than the saved ones')
    return found

def due(saved, scheduled, today):
    """The first automatic reading, then one a month on the scheduled run."""
    return saved['source'] != 'SerpApi' or scheduled and saved['retrieved'][:7] != today[:7]

def main(path=SCHOLAR, environ=os.environ, request=ask, today=None):
    today = today or datetime.now(timezone.utc).date().isoformat()
    saved = validate_scholar(json.loads(path.read_text(encoding='utf-8')))
    kept = f'Google Scholar: saved numbers of {saved["retrieved"]} used.'
    if not due(saved, environ.get('GITHUB_EVENT_NAME') == 'schedule', today):
        report([kept+' SerpApi was not contacted.'], environ); return 0
    if not environ.get('SERPAPI_KEY'):
        report([kept+' There is no repository secret named SERPAPI_KEY.'], environ); return 0
    author = parse_qs(urlsplit(json.loads((ROOT/'data/profile.json').read_text(encoding='utf-8'))['scholarly']['googleScholar']).query)['user'][0]
    try: found = numbers(request(environ['SERPAPI_KEY'], author), author, saved, today)
    except SyncError as reason:
        line = f'{kept} SerpApi was not used: {reason}'
        print('::warning::'+line); report([line], environ); return 0
    path.write_text(json.dumps(found, indent=2)+'\n', encoding='utf-8')
    if environ.get('GITHUB_OUTPUT'):
        with open(environ['GITHUB_OUTPUT'], 'a') as handle: handle.write('updated=true\n')
    report([f'Google Scholar: {found["citations"]:,} citations and an h-index of {found["h"]} read through SerpApi.'], environ)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
