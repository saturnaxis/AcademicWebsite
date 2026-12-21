"""Reject stale browser fixtures after the shared theme control redesign."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ThemeContract(unittest.TestCase):
    def test_no_retired_theme_selector(self):
        retired = 'theme-' + 'select'
        paths = [ROOT / 'index.template.html', ROOT / 'js/site.js']
        paths += sorted((ROOT / 'tests').rglob('*.py'))
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotIn(retired, path.read_text(encoding='utf-8'))
