import os,tempfile,time,unittest
from pathlib import Path
from freshness import validate_new_output_path,validate_fresh_output
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.p=Path(self.tmp.name)/'result.json'
 def test_unused_path(self):self.assertEqual(validate_new_output_path(self.p),self.p)
 def test_missing_result(self):
  with self.assertRaises(ValueError):validate_fresh_output(self.p,0)
 def test_existing_result(self):
  self.p.write_text('{}')
  with self.assertRaises(FileExistsError):validate_new_output_path(self.p)
 def test_fresh_result(self):
  start=time.time_ns();self.p.write_text('{}')
  self.assertTrue(validate_fresh_output(self.p,start))
 def test_stale_result(self):
  self.p.write_text('{}')
  with self.assertRaises(ValueError):validate_fresh_output(self.p,time.time_ns()+1000000000)
 def test_dangling_symlink(self):
  self.p.symlink_to(Path(self.tmp.name)/'missing')
  with self.assertRaises(FileExistsError):validate_new_output_path(self.p)
 def test_result_symlink(self):
  target=Path(self.tmp.name)/'target';target.write_text('{}');self.p.symlink_to(target)
  with self.assertRaises(ValueError):validate_fresh_output(self.p,0)
 def test_missing_parent(self):
  with self.assertRaises(ValueError):validate_new_output_path(Path(self.tmp.name)/'missing'/'out')
 def test_bad_timestamp(self):
  self.p.write_text('{}')
  with self.assertRaises(ValueError):validate_fresh_output(self.p,-1)
if __name__=='__main__':unittest.main()
