import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PublicationFigureTests(unittest.TestCase):
    def test_pending_manifest(self):
        manifest = json.loads((ROOT/'data/publication-figures.json').read_text())
        pubs = {p['id']: p for p in json.loads((ROOT/'data/publications.json').read_text())}
        self.assertIs(manifest['live_acquisition_enabled'], False)
        self.assertEqual(manifest['schema_version'], 1)
        entries = manifest['figures']
        self.assertEqual(len(entries), 4)
        self.assertEqual(len({e['publication_id'] for e in entries}), len(entries))
        for e in entries:
            p = pubs[e['publication_id']]
            self.assertEqual(p['links']['publication'], 'https://doi.org/'+e['doi'])
            self.assertEqual(p['figure']['permission_status'], 'approved')
            self.assertIn(f"Figure {e['figure_number']},", p['figure']['source_figure'])
            self.assertEqual(p['figure']['source_url'], 'https://doi.org/'+e['doi'])
            self.assertIsNone(e['scix_bibcode'])
            self.assertEqual(e['permission_status'], 'pending_review')
            self.assertRegex(e['arxiv_id'], r'^\d{4}\.\d{5}v\d+$')
            self.assertEqual(e['source_url'], 'https://arxiv.org/src/'+e['arxiv_id'])
            for key in ('source_sha256','archive_sha256'):
                self.assertRegex(e[key], r'^[a-f0-9]{64}$')
            self.assertNotIn('..', Path(e['source_asset']).parts)
            self.assertFalse(Path(e['source_asset']).is_absolute())
