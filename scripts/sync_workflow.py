"""Scheduled offline smoke check. No real credentials, network or public output."""
import json
import tempfile
from pathlib import Path
from scripts.scix_sync import FixtureClient, SyncError, refresh_fixture


def verify():
    bib = '2026ApJ..1234.0456Q'
    doc = dict(bibcode=bib, title=['Synthetic fixture'], author=['Fixture, A'],
               property=['REFEREED'], doi=['10.1234/fixture'], citation_count=2)
    search = (200, {}, {'response': {'numFound': 1, 'docs': [doc]}})
    metrics = (200, {}, {'paper_count': 1, 'citation_count': 2, 'h_index': 1})

    def client(responses):
        def transport(url, payload, headers, timeout):
            if headers.get('Authorization') != 'Bearer synthetic-token':
                raise SyncError('Unexpected fixture credential')
            return responses.pop(0)
        return FixtureClient(transport, synthetic=True, sleep=lambda _: None)

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'scix-fixture-snapshot.json'
        refresh_fixture(path, client([search, metrics, metrics]), 'fixture', {bib})
        before = path.read_bytes()
        if json.loads(before).get('synthetic') is not True:
            raise SyncError('Fixture marker missing')
        try:
            refresh_fixture(path, client([search, (403, {}, {})]), 'fixture', {bib})
        except SyncError:
            pass
        else:
            raise SyncError('Failure was not rejected')
        if path.read_bytes() != before:
            raise SyncError('Rollback failed')


def main():
    try:
        verify()
    except Exception:
        print('Offline synchronization verification failed; no public snapshot changed.')
        return 1
    print('Offline synchronization verification passed; live retrieval and promotion disabled.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
