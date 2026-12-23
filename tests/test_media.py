import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from scripts.media import manifest, verify, render_unk, ROOT
import shutil
class MediaTests(unittest.TestCase):
    def test_manifest_and_fallback(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            for name in ('data/media.json',*(m['poster'] for m in manifest().values())):
                dest=root/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
            verify(root)
            self.assertIn('Video unavailable',render_unk(root))
            with self.assertRaises(ValueError): verify(root,True)
            path=root/manifest(root)['unk-lab']['path'];path.parent.mkdir(parents=True);path.write_bytes(b'bad')
            with self.assertRaises(ValueError): verify(root,True)
            html=render_unk(root)
            self.assertIn('controls playsinline preload="none"',html)
            self.assertNotIn('autoplay',html)
            self.assertIn('aria-label="Play laboratory video"',html)
    def test_archive_exclusion(self):
        self.assertIn(':(exclude)assets/media/**',(ROOT/'.github/workflows/release.yml').read_text())
