"""Read the details, citation entries and citation counts of every listed paper from SciX into data/scix-citations.json.

    SCIX_API_TOKEN=... python -m scripts.scix_citations

SciX is asked when that file does not exist yet or holds no counts, and then by the monthly run only.
Every other deployment uses the file. The token comes only from the environment. A
missing token, an outage or an answer that fails a check leaves the saved values in
place, so this step never blocks a deployment. Messages are fixed text: no token,
header or response body is printed. A possible new paper is named by its SciX address
and never added to the list.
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

from scripts.citation import ARXIV, SNAPSHOT, bibcode, check_entry, check_published, differences, first_page, plain_field, read_snapshot, work_key
from scripts.papers import folded, load_listed, surname
from scripts.publication_merge import doi, scix_url

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://api.adsabs.harvard.edu/v1/'
FIELDS = 'bibcode,doi,identifier,author,citation_count,doctype,property,pub,pubdate,volume,page'
BATCH = 50
TIMEOUT = 15          # seconds for one request
BUDGET = 120          # seconds for the whole step
MAX_WAIT = 30         # longest Retry-After that is honored
MAX_BYTES = 2_000_000

class SyncError(Exception):
    """Only fixed messages without details of the request."""

def require(ok, message):
    if not ok: raise SyncError(message)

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

def ask(client, query, fields, rows):
    body = client.request('search/query?'+urlencode({'q': query, 'fl': fields, 'rows': rows}))
    docs = body.get('response', {}).get('docs') if isinstance(body.get('response'), dict) else None
    require(isinstance(docs, list), 'the answer was not in the expected form')
    for doc in docs:
        require(isinstance(doc, dict) and isinstance(doc.get('bibcode'), str) and all(isinstance(doc.get(k, []), list) for k in ('doi', 'identifier')),
                'the answer was not in the expected form')
    return docs

def search(client, keys):
    """The SciX records for each requested DOI, or for each arXiv number of a preprint."""
    preprints = bool(ARXIV.fullmatch(keys[0]))
    query = ' OR '.join('arXiv:'+k for k in keys) if preprints else 'doi:('+' OR '.join(f'"{k}"' for k in keys)+')'
    found = {}
    for doc in ask(client, query, FIELDS, 2*len(keys)):
        for value in (arxiv_numbers(doc) if preprints else {doi(v) for v in doc.get('doi', [])}) & set(keys):
            found.setdefault(value, []).append(doc)
    return found

def arxiv_numbers(doc):
    return {n for v in doc.get('identifier', []) if isinstance(v, str) and ARXIV.fullmatch(n := v.removeprefix('arXiv:'))}

def arxiv_number(doc):
    numbers = arxiv_numbers(doc)
    return numbers.pop() if len(numbers) == 1 else None

def published_version(doc):
    """The journal version, when SciX has one for a preprint."""
    dois = [d for v in doc.get('doi', []) if (d := doi(v)) and not d.startswith('10.48550/')]
    if doc.get('doctype') != 'article' or 'REFEREED' not in (doc.get('property') or []) or len(dois) != 1: return None
    issued = re.match(r'(\d{4})-(\d\d)', str(doc.get('pubdate')))
    if not issued: return None
    published = {'doi': dois[0], 'venue': doc.get('pub'), 'year': int(issued[1])}
    if 1 <= int(issued[2]) <= 12: published['month'] = int(issued[2])
    if str(doc.get('volume')).isdigit(): published['volume'] = int(doc['volume'])
    page = (doc.get('page') or [''])[0]
    if re.fullmatch(r'[A-Za-z]*\d+', str(page)): published['page'] = str(page)
    try: check_published(published)
    except ValueError: return None
    return published

def full_authors(doc, record):
    """The complete list for a paper whose stored list is shortened. Its first names must be the stored ones."""
    names, stored = doc.get('author'), record['authors']
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names): return None
    last = lambda values: [folded(surname(v)) for v in values]
    return names if len(names) > len(stored) and last(names[:len(stored)]) == last(stored) and 'quarles' in last(names) else None

def listed_differences(entry, record):
    """Where SciX disagrees with a listed paper."""
    text = entry['bibtex']
    pairs = (('year', plain_field(text, 'year'), record.get('year')), ('volume', plain_field(text, 'volume'), record.get('volume')),
             ('page', first_page(text), record.get('page', '').split('-')[0]), ('SciX identifier', entry['bibcode'], record.get('bibcode')))
    return [name for name, theirs, ours in pairs if theirs and ours and theirs != str(ours)]

def accept(key, record, docs, notes):
    """The one record that fits, or a plain note."""
    name = record['id']
    if len(docs) != 1: notes.append(f'{name}: {"not found in SciX" if not docs else "more than one SciX record"}'); return None
    number = arxiv_number(docs[0])
    if 'citation' in record and docs[0]['bibcode'] != bibcode(record): notes.append(f'{name}: SciX identifier differs from the reviewed one'); return None
    if record.get('arxiv') and number and number != record['arxiv']: notes.append(f'{name}: SciX arXiv number differs from the reviewed one'); return None
    return docs[0]

def details(record, doc):
    """What is saved beside the two citation entries."""
    entry, count = {}, doc.get('citation_count')
    if type(count) is int and count >= 0: entry['citations'] = count
    if 'more_authors' in record and (names := full_authors(doc, record)): entry['authors'] = names
    if record.get('kind') == 'preprint' and (published := published_version(doc)): entry['published'] = published
    return entry

def retrieve_batch(wanted, batch, client, notes):
    found, accepted, exports, entries = search(client, batch), {}, {}, {}
    for key in batch:
        if doc := accept(key, wanted[key], found.get(key, []), notes): accepted[key] = doc
    if not accepted: return entries
    for kind, start in (('bibtex', r'(?m:^@[A-Za-z]+\{)'), ('aastex', r'\\bibitem\[')):
        text = client.request('export/'+kind, {'bibcode': [doc['bibcode'] for doc in accepted.values()]}).get('export')
        require(isinstance(text, str), 'the answer was not in the expected form')
        exports[kind] = split_entries(text, start)
    for key, doc in accepted.items():
        record, code = wanted[key], doc['bibcode']
        entry = {'arxiv': arxiv_number(doc), 'bibcode': code, 'bibtex': exports['bibtex'].get(code), 'aastex': exports['aastex'].get(code)} | details(record, doc)
        try: check_entry(key, entry)
        except ValueError: notes.append(f'{record["id"]}: the SciX citation did not pass the checks'); continue
        entries[key] = entry
        if 'more_authors' in record and 'authors' not in entry: notes.append(f'{record["id"]}: the author list stays shortened, because SciX lists other first authors')
        if 'published' in entry: notes.append(f'{record["id"]}: published as https://doi.org/{entry["published"]["doi"]}. The page shows the journal version. Update data/papers.json')
    return entries

def retrieve(records, client):
    """Checked entries by DOI or arXiv number, and a plain note for each paper that keeps its stored values."""
    wanted = {key: r for r in records if (key := work_key(r))}
    entries, notes = {}, []
    ids = sorted(k for k in wanted if not ARXIV.fullmatch(k))
    for at in range(0, len(ids), BATCH): entries |= retrieve_batch(wanted, ids[at:at+BATCH], client, notes)
    if preprints := sorted(set(wanted)-set(ids)):
        try: entries |= retrieve_batch(wanted, preprints, client, notes)
        except SyncError as reason: notes.append(f'Preprints were not read: {reason}')
    return entries, notes

def new_papers(records, entries, orcid, client):
    """Addresses of papers that SciX links to the ORCID and the list does not have."""
    keys = {work_key(r) for r in records}
    numbers = {r.get('arxiv') for r in records} | {e['arxiv'] for e in entries.values()}
    codes = {r.get('bibcode') for r in records} | {e['bibcode'] for e in entries.values()}
    docs = ask(client, f'orcid:{orcid} doctype:(article OR eprint OR inbook OR book)', 'bibcode,doi,identifier', 200)
    return sorted(address for d in docs if d['bibcode'] not in codes and not arxiv_numbers(d) & numbers
                  and not {doi(v) for v in d.get('doi', [])} & keys and (address := scix_url(d['bibcode'])))

def due(saved, scheduled, today):
    """The first full reading, then one a month on the scheduled run."""
    return saved is None or not any('citations' in e for e in saved['entries'].values()) or (scheduled and saved['retrieved'][:7] != today[:7])

def report(lines, environ):
    print('\n'.join(lines))
    if environ.get('GITHUB_STEP_SUMMARY'):
        with open(environ['GITHUB_STEP_SUMMARY'], 'a') as handle: handle.write('\n'.join('- '+line for line in lines)+'\n')

def main(path=SNAPSHOT, environ=os.environ, connect=Client, today=None):
    studies = json.loads((ROOT/'data/publications.json').read_text())
    listed = load_listed(); records = studies+listed
    wanted = {work_key(r) for r in records}
    today = today or datetime.now(timezone.utc).date().isoformat()
    saved = read_snapshot(path) if path.exists() else None
    entries = {k: v for k, v in saved['entries'].items() if k in wanted} if saved else {}
    if not due(saved, environ.get('GITHUB_EVENT_NAME') == 'schedule', today):
        report([f'Papers from SciX: saved file of {saved["retrieved"]} used for {len(entries)} of {len(records)}. SciX was not contacted.'], environ)
        return 0
    fresh, notes = {}, []
    try:
        require(environ.get('SCIX_API_TOKEN'), 'no token is configured')
        client = connect(environ['SCIX_API_TOKEN'])
        fresh, notes = retrieve(records, client)
        orcid = json.loads((ROOT/'data/profile.json').read_text())['scholarly']['orcid'].rsplit('/', 1)[-1]
        notes += [f'Possible new paper, not on the site: {address}' for address in new_papers(records, fresh, orcid, client)]
    except SyncError as reason:
        notes.append(f'New papers were not looked for: {reason}' if fresh else f'SciX was not used: {reason}')
    entries |= fresh  # A paper without a new answer keeps its last one.
    if fresh:
        path.write_text(json.dumps({'source': 'SciX', 'retrieved': today, 'entries': dict(sorted(entries.items()))}, indent=1, ensure_ascii=False)+'\n')
        if environ.get('GITHUB_OUTPUT'):
            with open(environ['GITHUB_OUTPUT'], 'a') as handle: handle.write('updated=true\n')
    missing = [r['id'] for r in studies if work_key(r) not in entries and not ('arxiv' in r and 'citation' in r)]
    notes += [f'{ident}: no stored backup, so it has no arXiv or citation button in this build' for ident in missing]
    if without := sum(work_key(r) not in entries for r in listed): notes.append(f'{without} listed papers have no Cite button in this build')
    for record in records:
        if (value := work_key(record)) not in entries: continue
        fields = differences(entries[value], record) if 'links' in record else listed_differences(entries[value], record) if value in fresh and 'published' not in entries[value] else []
        if fields: notes.append(f'{record["id"]}: SciX differs from the reviewed {", ".join(fields)}')
    for note in notes: print('::warning::'+note)
    report([f'Papers from SciX: {len(fresh)} of {len(records)} read. Saved or stored values used for the rest.']+notes, environ)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
