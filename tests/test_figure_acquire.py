import io
import tempfile
import tarfile
import unittest
from pathlib import Path
from scripts.figure_acquire import acquire, digest, extract, safe_name

import importlib.util
@unittest.skipUnless(importlib.util.find_spec("PIL") and importlib.util.find_spec("fitz"), "Optional figure tooling not installed")
class FigureAcquisitionTests(unittest.TestCase):
    def fixture(self, root, name='figure.png', duplicate=False, link=False):
        from PIL import Image
        stream = io.BytesIO(); Image.new('RGB',(12,8),'blue').save(stream,format='PNG'); data=stream.getvalue()
        archive=root/'arXiv-1234.56789v1.tar.gz'
        with tarfile.open(archive,'w:gz') as tar:
            for _ in range(2 if duplicate else 1):
                member=tarfile.TarInfo(name); member.size=len(data)
                if link: member.type=tarfile.SYMTYPE; member.linkname='/etc/passwd'; member.size=0
                tar.addfile(member, None if link else io.BytesIO(data))
        entry=dict(publication_id='test-paper',arxiv_id='1234.56789v1',source_asset='figure.png',original_format='png',permission_status='pending_review',archive_sha256=digest(archive.read_bytes()),source_sha256=digest(data))
        return archive,entry,data

    def test_unsafe_names(self):
        for name in ('../a','/a','a/../../b','a\\b'):
            with self.assertRaises(ValueError): safe_name(name)

    def test_archive_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for options in ({'duplicate':True},{'link':True},{'name':'../figure.png'}):
                archive,entry,_=self.fixture(root,**options)
                with self.assertRaises(ValueError): extract(archive,entry)
            archive,entry,data=self.fixture(root)
            self.assertEqual(extract(archive,entry),data)
            for key in ('archive_sha256','source_sha256'):
                with self.assertRaises(ValueError): extract(archive,dict(entry,**{key:'0'*64}))

    def test_isolation_determinism_and_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); _,entry,data=self.fixture(root)
            manifest=dict(schema_version=1,live_acquisition_enabled=False,figures=[dict(entry,publication_id='bad',source_sha256='0'*64),entry])
            a=acquire(manifest,root,root/'a'); b=acquire(manifest,root,root/'b')
            self.assertEqual([r['status'] for r in a],['failed','candidate'])
            self.assertEqual(a,b)
            self.assertEqual((root/'a/test-paper/original.png').read_bytes(),data)
            self.assertFalse((root/'a/bad').exists())
            self.assertEqual(acquire(manifest,root,root/'a')[1]['status'],'failed')
            with self.assertRaises(ValueError): acquire(dict(manifest,live_acquisition_enabled=True),root,root/'c')
