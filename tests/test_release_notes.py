import unittest
from scripts.release_notes import release_notes


class ReleaseNotesTests(unittest.TestCase):
    def test_extract_only_milestone(self):
        text = '# Changelog\n\n## v0.1.00 — Architecture\n- Accepted.\n\n## v0.0.04 — Corrections\n- Older.\n'
        self.assertEqual(release_notes('0.1.00', '0.1.00\n', text), '## v0.1.00 — Architecture\n- Accepted.\n')

    def test_reject_invalid(self):
        good = '## v0.1.00 — Architecture\n- Accepted.\n'
        for version, source, notes in [('0.0.04.02','0.0.04.02',good), ('0.0.04','0.0.04',good), ('0.1.00','0.2.00',good), ('0.1.00','0.1.00',good+good), ('0.1.00','0.1.00',good.replace('Architecture','Architecture (in development)')), ('0.1.00','0.1.00',''), ('00.1.00','00.1.00',good)]:
            with self.subTest(version=version, notes=notes), self.assertRaises(ValueError):
                release_notes(version, source, notes)

    def test_classification(self):
        from scripts.milestone import milestone
        for version in ('0.1.00','0.2.00','1.0.00'):
            self.assertEqual(milestone(version),version)
        for version in ('0.0.11','0.2.00.03','0.2.00.08.01','0.2.01','0.2.12','0.2.13.01','00.2.00','0.2.00\nother',''):
            self.assertEqual(milestone(version),'')

    def test_changelog_names_nobody(self):
        # GitHub publishes the changelog as release notes, so it stays impersonal.
        import json, re
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        text = (root / 'CHANGELOG.md').read_text(encoding='utf-8')
        read = lambda name: json.loads((root / 'data' / name).read_text(encoding='utf-8'))
        career = read('career.json')
        private = set(read('profile.json')['name'].split()) | {s['name'] for s in read('students.json')}
        private |= {r[key] for group in career.values() if isinstance(group, list) for r in group if isinstance(r, dict) for key in ('institution', 'organization') if key in r}
        private |= {'ETAMU', 'UNK', 'VSU', 'East Texas', 'Valdosta', 'Kearney', 'Arlington', 'Oklahoma', 'NASA Ames', 'Georgia Tech', 'syllabi', 'the owner'}
        found = sorted(word for word in private if re.search(rf'\b{re.escape(word)}\b', text, re.I))
        self.assertEqual(found, [])
        self.assertNotRegex(text, r'[\w.+-]+@[\w-]+\.')
        self.assertNotRegex(text, r'\b(?:my|me|mine)\b')

    def test_current_changelog_heading_matches_version(self):
        import re
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        version = (root / 'VERSION').read_text().strip()
        headings = re.findall(r'^## v([0-9.]+) — (.+)$', (root / 'CHANGELOG.md').read_text(), re.M)
        self.assertRegex(version, r'^(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.[0-9]{2}(?:\.[0-9]{2}){0,2}$', 'Current VERSION must have three to five components')
        self.assertTrue(headings, 'Missing changelog version headings')
        self.assertEqual(headings[0][0], version)
        if len(version.split('.')) >= 4:
            self.assertIn('(in development)', headings[0][1])
        else:
            self.assertNotIn('(in development)', headings[0][1])
