import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts import sync_workflow

ROOT = Path(__file__).resolve().parents[1]


class WorkflowTests(unittest.TestCase):
    def test_smoke(self):
        result = subprocess.run([sys.executable, '-m', 'scripts.sync_workflow'], cwd=ROOT,
                                env={**os.environ, 'SCIX_API_TOKEN': 'private-test-marker'},
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertNotIn('private-test-marker', result.stdout + result.stderr)
        self.assertIn('promotion disabled', result.stdout)

    def test_sanitized_failure(self):
        with patch.object(sync_workflow, 'verify', side_effect=RuntimeError('private-test-marker')):
            with patch('builtins.print') as output:
                self.assertEqual(sync_workflow.main(), 1)
                self.assertNotIn('private-test-marker', str(output.call_args))

    def test_workflow_boundary(self):
        text = (ROOT / '.github/workflows/sync-publications.yml').read_text()
        fixture, live = text.split('  live:\n')
        self.assertIn("cron: '23 8 1 * *'", fixture)
        self.assertIn('workflow_dispatch:', fixture)
        self.assertIn('contents: read', fixture)
        self.assertIn('cancel-in-progress: false', fixture)
        self.assertIn("github.ref == 'refs/heads/main'", fixture)
        self.assertNotIn('secrets.', fixture)
        self.assertIn('if: ${{ false }}', live)
        self.assertIn('SCIX_API_TOKEN: ${{ secrets.SCIX_API_TOKEN }}', live)
        self.assertIn('run: exit 1', live)
        for forbidden in ('git push', 'gh workflow', 'upload-artifact', 'contents: write', 'pages: write'):
            self.assertNotIn(forbidden, text)
