from pathlib import Path
import re
import unittest
ROOT=Path(__file__).resolve().parents[1]
class WorkflowIntegrity(unittest.TestCase):
    def test_browser_gates(self):
        expected={'responsive_injected','unk_browser','theme_browser','header_browser','footer_browser','activity_browser','http_browser','dialog_injected','privacy_browser'}
        for name in ('pages','release'):
            text=(ROOT/'.github/workflows'/f'{name}.yml').read_text()
            gate=text.split('name: Browser regression gate\n        run: |\n',1)[1].split('      - name:',1)[0]
            commands=[]
            for line in gate.splitlines():
                match=re.fullmatch(r'          python tests/(\w+)\.py',line)
                self.assertIsNotNone(match,line)
                commands.append(match[1])
            self.assertEqual(set(commands),expected)
            self.assertEqual(len(commands),len(expected))
            self.assertTrue(all(x=='ubuntu-24.04' for x in re.findall(r'runs-on: (\S+)',text)))
