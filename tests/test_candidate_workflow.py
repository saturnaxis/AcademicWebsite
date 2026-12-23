"""Dependency-free guardrails for the non-deploying validation workflow."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class CandidateWorkflow(unittest.TestCase):
    def test_isolation(self):
        text = (ROOT / '.github/workflows/validate.yml').read_text()
        for required in ('contents: read', 'persist-credentials: false',
                         'workflow_dispatch:',
                         'pull_request:\n    branches: [main]',
                         'ref: ${{ github.sha }}', 'cancel-in-progress: true',
                         'test "$(git rev-parse HEAD)" = "$EXPECTED_SHA"'):
            self.assertIn(required, text)
        # main has its own gate; this workflow runs for pull requests or by hand.
        self.assertNotIn('push:', text)
        for forbidden in ('pull_request_target', 'secrets.', 'contents: write',
                          'pages: write', 'id-token: write', 'deploy-pages',
                          'upload-pages-artifact', 'release.yml', 'continue-on-error'):
            self.assertNotIn(forbidden, text)

    def test_full_gate(self):
        text = (ROOT / '.github/workflows/validate.yml').read_text()
        self.assertIn('python scripts/preflight.py', text)
        self.assertIn('python tests/ci_browser.py --full --workers 2', text)
        self.assertIn("if: github.event_name != 'workflow_dispatch' || inputs.scope == 'full'", text)
        self.assertIn('name: Candidate full verification', text)
        self.assertIn('needs: validate', text)
        self.assertIn('if: always()', text)
        self.assertIn('test "$RESULT" = success', text)
        self.assertIn('[ "$SCOPE" != full ]', text)
        self.assertIn('exit 1', text.split('name: Require comprehensive success')[1])
