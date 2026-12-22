import hashlib
import tempfile
import unittest
from pathlib import Path
from scripts.figure_sync import stage, probe_request, live_probe, ROOT


class FigureSyncTests(unittest.TestCase):
    def test_staging_and_failure_isolation(self):
        data = b'synthetic archive'
        entry = dict(publication_id='one', arxiv_id='1234.56789v1', source_url='https://arxiv.org/src/1234.56789v1', permission_status='pending_review', archive_sha256=hashlib.sha256(data).hexdigest())
        manifest = dict(schema_version=1, live_acquisition_enabled=False, figures=[dict(entry, publication_id='bad', source_url='https://example.org'), entry])
        calls = []
        def transport(url, limit):
            calls.append(url)
            return data
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(stage(manifest, root, transport), ['bad'])
            self.assertEqual(calls, [entry['source_url']])
            self.assertEqual((root/'arXiv-1234.56789v1.tar.gz').read_bytes(), data)
            self.assertEqual(stage(dict(manifest, figures=[dict(entry, archive_sha256='0'*64)]), root, transport), ['one'])
            with self.assertRaises(ValueError): stage(dict(manifest, live_acquisition_enabled=True), root, transport)

    def test_probe_disabled(self):
        self.assertTrue(probe_request('2025ApJ...123..456Q').endswith('/graphics'))
        with self.assertRaises(ValueError): probe_request('../secret')
        with self.assertRaises(RuntimeError): live_probe()

    def test_workflow_boundaries(self):
        text = (ROOT/'.github/workflows/sync-figures.yml').read_text()
        for fragment in ('contents: read', 'persist-credentials: false', 'github.event.repository.private', 'if: ${{ false }}', 'retention-days: 3', 'data/publication-figures.json', 'runner.temp'):
            self.assertIn(fragment, text)
        self.assertNotIn('git push', text)
        self.assertNotIn('contents: write', text)
        self.assertEqual(text.count('secrets.SCIX_API_TOKEN'), 1)
