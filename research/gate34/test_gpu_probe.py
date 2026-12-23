import json,subprocess,sys,tempfile,unittest
from pathlib import Path
from gpu_probe import MAX_MIB,MAX_REPEATS,run,validate
class FakeCuda:
 @staticmethod
 def is_available():return False
class FakeTorch:cuda=FakeCuda()
class Tests(unittest.TestCase):
 def test_skip(self):self.assertEqual(run(torch_module=FakeTorch())['status'],'skipped')
 def test_skip_does_not_claim_gpu(self):self.assertFalse(run(torch_module=FakeTorch())['gpu_measured'])
 def test_minimum(self):validate(1,1)
 def test_maximum(self):validate(MAX_MIB,MAX_REPEATS)
 def test_negative_size(self):
  with self.assertRaises(ValueError):validate(-1,2)
 def test_oversized(self):
  with self.assertRaises(ValueError):validate(MAX_MIB+1,2)
 def test_zero_repeats(self):
  with self.assertRaises(ValueError):validate(1,0)
 def test_too_many_repeats(self):
  with self.assertRaises(ValueError):validate(1,MAX_REPEATS+1)
 def test_boolean_rejected(self):
  with self.assertRaises(ValueError):validate(True,1)
 def test_real_environment_does_not_fabricate_gpu(self):
  result=run(1,1);self.assertIn(result['status'],('skipped','measured'))
  self.assertEqual(result['gpu_measured'],result['status']=='measured')
 def test_cli_writes_json(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'result.json'
   subprocess.run([sys.executable,str(Path(__file__).with_name('gpu_probe.py')),'--mib','1','--repeats','1','--out',str(path)],check=True,stdout=subprocess.DEVNULL)
   self.assertIn('status',json.loads(path.read_text()))
if __name__=='__main__':unittest.main()
