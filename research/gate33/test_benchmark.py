import tempfile,unittest
from benchmark import measure_cpu,measure_ram,measure_fs,gpu_status,run
class Tests(unittest.TestCase):
 def test_cpu_positive(self):self.assertGreater(measure_cpu(16,2)['median_gflops_est'],0)
 def test_cpu_bounds(self):
  with self.assertRaises(ValueError):measure_cpu(8)
 def test_ram_copy(self):self.assertGreater(measure_ram(1,2)['median_gib_per_s'],0)
 def test_ram_bounds(self):
  with self.assertRaises(ValueError):measure_ram(0)
 def test_fs_temp_cleanup(self):
  with tempfile.TemporaryDirectory() as d:
   r=measure_fs(d,1,2);self.assertEqual(len(r['samples']),2)
   import os
   self.assertEqual(os.listdir(d),[])
 def test_fs_bounds(self):
  with self.assertRaises(ValueError):measure_fs(mebibytes=0)
 def test_gpu_status(self):self.assertIn('available',gpu_status())
 def test_run(self):
  with tempfile.TemporaryDirectory() as d:
   r=run(d,16,1,1,1)
   self.assertTrue(set(['cpu','ram','filesystem','gpu']).issubset(r))
if __name__=='__main__':unittest.main()
