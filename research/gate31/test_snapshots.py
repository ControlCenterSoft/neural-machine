import tempfile,unittest
from pathlib import Path
from snapshots import SnapshotNDS
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.n=SnapshotNDS(self.t.name);self.n.commit({'tensor':b'old'})
 def test_snapshot(self):self.assertEqual(self.n.snapshot('s1')['generation'],1)
 def test_read_at(self):
  self.n.snapshot('s1');self.n.commit({'tensor':b'new'})
  self.assertEqual(self.n.read_at('s1','tensor'),b'old')
 def test_restore(self):
  self.n.snapshot('s1');self.n.commit({'tensor':b'new','knowledge':b'fact'})
  self.assertEqual(self.n.restore('s1',expected_generation=2),3)
  self.assertEqual(self.n.read('tensor'),b'old')
  self.assertNotIn('knowledge',self.n.verify_manifest()['objects'])
 def test_duplicate(self):
  self.n.snapshot('s1')
  with self.assertRaises(FileExistsError):self.n.snapshot('s1')
 def test_stale(self):
  self.n.snapshot('s1')
  with self.assertRaises(RuntimeError):self.n.restore('s1',expected_generation=0)
 def test_failpoint_snapshot(self):
  with self.assertRaises(RuntimeError):self.n.snapshot('s1',failpoint='before_write')
  self.assertFalse((Path(self.t.name)/'snapshots/s1.json').exists())
 def test_failpoint_restore(self):
  self.n.snapshot('s1');self.n.commit({'tensor':b'new'})
  with self.assertRaises(RuntimeError):self.n.restore('s1',failpoint='before_publish')
  self.assertEqual(self.n.read('tensor'),b'new')
 def test_corruption(self):
  self.n.snapshot('s1')
  (self.n.blobs/self.n.verify_manifest()['objects']['tensor']).write_bytes(b'bad')
  with self.assertRaises(ValueError):self.n.restore('s1')
 def test_bad_name(self):
  with self.assertRaises(ValueError):self.n.snapshot('../bad')
 def test_reopen(self):
  self.n.snapshot('s1');m=SnapshotNDS(self.t.name)
  self.assertEqual(m.read_at('s1','tensor'),b'old')
 def test_audit(self):
  self.n.snapshot('s1');self.assertTrue(self.n.audit_snapshots()['verified'])
 def test_symlink(self):
  self.n.snapshot('s1');p=self.n.snapshots/'s1.json';p.rename(self.n.snapshots/'real')
  p.symlink_to(self.n.snapshots/'real')
  with self.assertRaises(ValueError):self.n.read_snapshot('s1')
if __name__=='__main__':unittest.main()
