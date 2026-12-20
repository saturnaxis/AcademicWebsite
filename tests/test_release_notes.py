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
