"""Offline-only SciX adapter. No production entry point or network transport.
Injected transport returns (status, headers, decoded JSON); endpoint contract
is provisional until authorized integration verification.
"""
import json
import os
import re
import tempfile
import time
from pathlib import Path
from datetime import datetime, timezone

BASE = 'https://api.adsabs.harvard.edu/v1/'
FIELDS = ('bibcode', 'title', 'author', 'pubdate', 'year', 'pub', 'doctype', 'property', 'doi', 'citation_count')
METRICS = ('paper_count', 'citation_count', 'h_index')

class SyncError(Exception):
    """Only fixed, non-sensitive diagnostic messages."""

def require(ok, message='Invalid response schema'):
    if not ok:
        raise SyncError(message)

def count(value):
    require(type(value) is int and value >= 0)
    return value

def strings(value):
    require(isinstance(value, list) and all(isinstance(x, str) and x.strip() for x in value))
    return value

def normalize(doc):
    require(isinstance(doc, dict))
    bib = doc.get('bibcode')
    require(isinstance(bib, str) and re.fullmatch(r'[A-Za-z0-9.&]{19}', bib) is not None)
    titles = strings(doc.get('title'))
    authors = strings(doc.get('author'))
    require(len(titles) == 1 and bool(authors))
    result = {'bibcode': bib, 'title': titles[0], 'authors': authors}
    for key in ('pubdate', 'year', 'pub', 'doctype'):
        value = doc.get(key)
        require(value is None or isinstance(value, str))
        result[key] = value
    props = strings(doc.get('property', []))
    result['refereed'] = True if 'REFEREED' in props else False if 'NOT REFEREED' in props else None
    dois = [re.sub(r'^https?://(?:dx\.)?doi\.org/|^doi:\s*', '', x.strip(), flags=re.I).lower() for x in strings(doc.get('doi', []))]
    require(all(re.fullmatch(r'10\.\d{4,9}/\S+', x) for x in dois))
    result['doi'] = sorted(set(dois))
    result['citation_count'] = count(doc['citation_count']) if doc.get('citation_count') is not None else None
    return result

class FixtureClient:
    """Explicit synthetic transport only; live mode is unconditionally blocked."""
    def __init__(self, transport, *, synthetic=False, live=False, sleep=time.sleep):
        require(synthetic is True and not live, 'Live retrieval disabled; policy and identity approval required')
        self.transport, self.sleep = transport, sleep
        self.token = 'synthetic-token'

    def request(self, endpoint, payload):
        require(endpoint in ('search/query', 'metrics'), 'Endpoint not allowed')
        for attempt in range(3):
            try:
                status, headers, body = self.transport(BASE + endpoint, payload, {'Authorization': 'Bearer ' + self.token}, 15)
            except Exception:
                status, headers, body = 503, {}, None
            if status == 200:
                require(isinstance(body, dict))
                return body
            if status not in (429, 500, 502, 503, 504) or attempt == 2:
                raise SyncError('Retrieval failed; snapshot retained')
            try:
                delay = int(headers.get('Retry-After', 2 ** attempt))
            except (ValueError, TypeError, AttributeError):
                raise SyncError('Unsupported retry delay') from None
            require(0 <= delay <= 60, 'Retry delay exceeds budget')
            self.sleep(delay)
        raise SyncError('Retrieval failed')

def retrieve(client, query, approved_bibcodes, *, page_size=100, max_pages=20, metric_batch=100):
    require(isinstance(query, str) and bool(query.strip()) and bool(approved_bibcodes), 'Identity not confirmed')
    require(1 <= page_size <= 200 and 1 <= max_pages <= 50 and 1 <= metric_batch <= 200)
    records, seen, dois, total = [], set(), set(), None
    for page in range(max_pages):
        body = client.request('search/query', {'q': query, 'fl': ','.join(FIELDS), 'rows': page_size, 'start': page * page_size, 'sort': 'bibcode asc'})
        response = body.get('response')
        require(isinstance(response, dict))
        n = count(response.get('numFound'))
        if total is None:
            total = n
        require(n == total and n <= page_size * max_pages, 'Incomplete pagination')
        docs = response.get('docs')
        require(isinstance(docs, list) and len(docs) == min(page_size, total - len(records)), 'Incomplete pagination')
        for doc in docs:
            record = normalize(doc)
            bib = record['bibcode']
            require(bib in approved_bibcodes, 'Unreviewed author match')
            require(bib not in seen and not dois.intersection(record['doi']), 'Conflicting identifiers require review')
            seen.add(bib); dois.update(record['doi']); records.append(record)
        if len(records) == total:
            break
    require(seen == set(approved_bibcodes), 'Identity set changed; review required')
    metrics = {}
    for scope, ids in [('all', sorted(seen)), ('refereed', sorted(r['bibcode'] for r in records if r['refereed'] is True))]:
        # Aggregate h-index is not additive. Fail closed rather than combine batch h-indices.
        if not ids:
            metrics[scope] = None
            continue
        require(len(ids) <= metric_batch, 'Aggregate metrics exceed single-batch budget')
        body = client.request('metrics', {'bibcodes': ids})
        values = {k: count(body[k]) if body.get(k) is not None else None for k in METRICS}
        require(values['paper_count'] == len(ids), 'Metrics scope mismatch')
        require(values['h_index'] is None or values['h_index'] <= len(ids))
        metrics[scope] = values
    return {'source': 'SciX', 'synthetic': True, 'synchronized_at': datetime.now(timezone.utc).isoformat(), 'publications': records, 'metrics': metrics}

def refresh_fixture(path, client, query, approved_bibcodes, **kwargs):
    """Atomic combined fixture snapshot; never use canonical publication path."""
    path = Path(path)
    require(path.name == 'scix-fixture-snapshot.json', 'Only fixture snapshot destination allowed')
    snapshot = retrieve(client, query, approved_bibcodes, **kwargs)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as handle:
            tmp = Path(handle.name)
            json.dump(snapshot, handle, allow_nan=False)
            handle.flush(); os.fsync(handle.fileno())
        os.replace(tmp, path)
    except (OSError, ValueError):
        raise SyncError('Snapshot write failed') from None
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
    return snapshot
