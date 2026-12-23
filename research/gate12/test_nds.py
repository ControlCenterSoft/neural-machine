import tempfile,unittest
from pathlib import Path
from nds import NDS,sha256
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name);self.s=NDS(self.root)
 def test_initial(self):self.assertEqual(self.s.audit()['generation'],0)
 def test_roundtrip(self):self.s.commit({'a':b'abc'});self.assertEqual(self.s.read('a'),b'abc')
 def test_generation(self):self.assertEqual(self.s.commit({'a':b'1'}),1);self.assertEqual(self.s.commit({'b':b'2'}),2)
 def test_multi(self):self.s.commit({'a':b'1','b':b'2'});self.assertEqual(self.s.audit()['objects'],2)
 def test_reopen(self):self.s.commit({'a':b'1'});self.assertEqual(NDS(self.root).read('a'),b'1')
 def test_dedup(self):self.s.commit({'a':b'x','b':b'x'});self.assertEqual(len(list((self.root/'blobs').iterdir())),1)
 def test_overwrite(self):self.s.commit({'a':b'old'});self.s.commit({'a':b'new'});self.assertEqual(self.s.read('a'),b'new')
 def test_stale(self):
  self.s.commit({'a':b'1'})
  with self.assertRaises(RuntimeError):self.s.commit({'b':b'2'},expected_generation=0)
 def test_corrupt_blob(self):
  self.s.commit({'a':b'1'});(self.root/'blobs'/sha256(b'1')).write_bytes(b'bad')
  with self.assertRaises(ValueError):self.s.read('a')
 def test_corrupt_manifest(self):
  (self.root/'manifest.json').write_text('{}')
  with self.assertRaises(ValueError):NDS(self.root)
 def test_bad_key(self):
  with self.assertRaises(ValueError):self.s.commit({'../escape':b'1'})
 def test_nonbytes(self):
  with self.assertRaises(TypeError):self.s.commit({'a':'1'})
 def test_empty(self):
  with self.assertRaises(ValueError):self.s.commit({})
 def test_orphan(self):
  (self.root/'blobs'/sha256(b'orphan')).write_bytes(b'orphan')
  self.assertEqual(self.s.audit()['objects'],0)
 def test_bad_batch(self):
  with self.assertRaises(TypeError):self.s.commit({'good':b'1','bad':'no'})
  self.assertEqual(self.s.audit()['objects'],0)
 def test_pending(self):
  (self.root/'.pending-abandoned').write_bytes(b'partial')
  self.assertEqual(NDS(self.root).audit()['objects'],0)
if __name__=='__main__':unittest.main()
