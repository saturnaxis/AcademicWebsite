"""Read arXiv numbers and citation entries from SciX into data/scix-citations.json.

    SCIX_API_TOKEN=... python -m scripts.scix_citations

SciX is asked when that file does not exist yet, and then by the monthly run only.
Every other deployment uses the file. The token comes only from the environment. A
missing token, an outage or an answer that fails a check leaves the saved values in
place, so this step never blocks a deployment. Messages are fixed text: no token,
header or response body is printed.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from scripts.citation import ARXIV, SNAPSHOT, bibcode, check_entry, differences, read_snapshot
from scripts.publication_merge import doi
from scripts.scix_sync import BASE, SyncError, require

ROOT = Path(__file__).resolve().parents[1]
BATCH = 50
TIMEOUT = 15          # seconds for one request
BUDGET = 120          # seconds for the whole step
MAX_WAIT = 30         # longest Retry-After that is honored
MAX_BYTES = 2_000_000

class NoRedirect(HTTPRedirectHandler):
    """A redirect would send the token to another address."""
    def redirect_request(self, *args): return None

class Client:
    def __init__(self, token, base=BASE, sleep=time.sleep, clock=time.monotonic):
        require(isinstance(token, str) and re.fullmatch(r'[A-Za-z0-9_-]{20,200}', token), 'the token is not usable')
        self.token, self.base, self.sleep, self.clock = token, base, sleep, clock
        self.opener, self.deadline = build_opener(NoRedirect), clock()+BUDGET

    def request(self, path, payload=None):
        """One JSON answer. A busy or failing server is asked once more, then left alone."""
        data = None if payload is None else json.dumps(payload).encode()
        headers = {'Authorization': 'Bearer '+self.token, 'Accept': 'application/json', 'User-Agent': 'static-site-build'}
        if data is not None: headers['Content-Type'] = 'application/json'
        for attempt in range(2):
            require(self.clock() < self.deadline, 'SciX took too long')
            wait = '2'
            try:
                with self.opener.open(Request(self.base+path, data=data, headers=headers), timeout=TIMEOUT) as response:
                    body = response.read(MAX_BYTES+1)
                require(len(body) <= MAX_BYTES, 'the answer was too large')
                body = json.loads(body)
                require(isinstance(body, dict), 'the answer was not in the expected form')
                return body
            except HTTPError as error:
                status, wait = error.code, error.headers.get('Retry-After') or wait
                error.close()
                require(status not in (401, 403), 'SciX refused the token')
                require(status == 429 or status >= 500, 'SciX rejected the request')
            except (URLError, OSError): pass
            except ValueError: raise SyncError('the answer was not in the expected form') from None
            if attempt == 0:
                require(wait.isdigit() and int(wait) <= MAX_WAIT, 'SciX is busy')
                self.sleep(int(wait))
        raise SyncError('SciX could not be reached')

def split_entries(text, start):
    """Map each exported entry to its bibcode."""
    entries = {}
    for part in re.split(f'(?={start})', text):
        part = part.strip()
        if not part: continue
        found = re.match(r'@[A-Za-z]+\{([^,\s]+),|\\bibitem\[[^\n]*?\]\{([^}\s]+)\}', part)
        require(found is not None, 'the answer was not in the expected form')
        key = found[1] or found[2]
        require(key not in entries, 'SciX returned an entry twice')
        entries[key] = part
    return entries

def search(client, dois):
    """The one SciX record for each requested DOI."""
    query = 'doi:('+' OR '.join(f'"{d}"' for d in dois)+')'
    body = client.request('search/query?'+urlencode({'q': query, 'fl': 'bibcode,doi,identifier', 'rows': 2*len(dois)}))
    docs = body.get('response', {}).get('docs') if isinstance(body.get('response'), dict) else None
    require(isinstance(docs, list), 'the answer was not in the expected form')
    found = {}
    for doc in docs:
        require(isinstance(doc, dict) and isinstance(doc.get('bibcode'), str) and all(isinstance(doc.get(k, []), list) for k in ('doi', 'identifier')),
                'the answer was not in the expected form')
        for value in {doi(v) for v in doc.get('doi', [])} & set(dois):
            found.setdefault(value, []).append(doc)
    return found

def arxiv_number(doc):
    numbers = {v.removeprefix('arXiv:') for v in doc.get('identifier', []) if isinstance(v, str)}
    numbers = sorted(n for n in numbers if ARXIV.fullmatch(n))
    return numbers[0] if len(numbers) == 1 else None

def retrieve(records, client):
    """Checked entries by DOI, and a plain note for each study that keeps its stored values."""
    wanted = {doi(r['links'].get('publication')): r for r in records}
    wanted.pop(None, None)
    entries, notes = {}, []
    ids = sorted(wanted)
    for at in range(0, len(ids), BATCH):
        batch = ids[at:at+BATCH]
        found, accepted = search(client, batch), {}
        for value in batch:
            record, docs = wanted[value], found.get(value, [])
            number = arxiv_number(docs[0]) if len(docs) == 1 else None
            if len(docs) != 1: notes.append(f'{record["id"]}: {"not found in SciX" if not docs else "more than one SciX record"}')
            elif 'citation' in record and docs[0]['bibcode'] != bibcode(record): notes.append(f'{record["id"]}: SciX identifier differs from the reviewed one')
            elif record.get('arxiv') and number and number != record['arxiv']: notes.append(f'{record["id"]}: SciX arXiv number differs from the reviewed one')
            else: accepted[value] = (docs[0]['bibcode'], number)
        if not accepted: continue
        keys = [key for key, _ in accepted.values()]
        exports = {}
        for kind, start in (('bibtex', r'(?m:^@[A-Za-z]+\{)'), ('aastex', r'\\bibitem\[')):
            text = client.request('export/'+kind, {'bibcode': keys}).get('export')
            require(isinstance(text, str), 'the answer was not in the expected form')
            exports[kind] = split_entries(text, start)
        for value, (key, number) in accepted.items():
            entry = {'arxiv': number, 'bibcode': key, 'bibtex': exports['bibtex'].get(key), 'aastex': exports['aastex'].get(key)}
            try: check_entry(value, entry)
            except ValueError: notes.append(f'{wanted[value]["id"]}: the SciX citation did not pass the checks'); continue
            entries[value] = entry
    return entries, notes

def due(saved, scheduled, today):
    """The first reading, then one a month on the scheduled run."""
    return saved is None or (scheduled and saved['retrieved'][:7] != today[:7])

def report(lines, environ):
    print('\n'.join(lines))
    if environ.get('GITHUB_STEP_SUMMARY'):
        with open(environ['GITHUB_STEP_SUMMARY'], 'a') as handle: handle.write('\n'.join('- '+line for line in lines)+'\n')

def main(path=SNAPSHOT, environ=os.environ, connect=Client, today=None):
    records = json.loads((ROOT/'data/publications.json').read_text())
    wanted = {doi(r['links'].get('publication')) for r in records}
    today = today or datetime.now(timezone.utc).date().isoformat()
    saved = read_snapshot(path) if path.exists() else None
    entries = {k: v for k, v in saved['entries'].items() if k in wanted} if saved else {}
    if not due(saved, environ.get('GITHUB_EVENT_NAME') == 'schedule', today):
        report([f'Citations from SciX: saved file of {saved["retrieved"]} used for {len(entries)} of {len(records)}. SciX was not contacted.'], environ)
        return 0
    try:
        require(environ.get('SCIX_API_TOKEN'), 'no token is configured')
        fresh, notes = retrieve(records, connect(environ['SCIX_API_TOKEN']))
    except SyncError as reason:
        fresh, notes = {}, [f'SciX was not used: {reason}']
    entries |= fresh  # A paper without a new answer keeps its last one.
    if fresh:
        path.write_text(json.dumps({'source': 'SciX', 'retrieved': today, 'entries': dict(sorted(entries.items()))}, indent=1, ensure_ascii=False)+'\n')
        if environ.get('GITHUB_OUTPUT'):
            with open(environ['GITHUB_OUTPUT'], 'a') as handle: handle.write('updated=true\n')
    missing = [r['id'] for r in records if doi(r['links'].get('publication')) not in entries and not ('arxiv' in r and 'citation' in r)]
    notes += [f'{ident}: no stored backup, so it has no arXiv or citation button in this build' for ident in missing]
    for record in records:
        fields = differences(entries[value], record) if (value := doi(record['links'].get('publication'))) in entries else []
        if fields: notes.append(f'{record["id"]}: SciX differs from the reviewed {", ".join(fields)}')
    for note in notes: print('::warning::'+note)
    report([f'Citations from SciX: {len(fresh)} of {len(records)} read. Saved or stored values used for the rest.']+notes, environ)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
