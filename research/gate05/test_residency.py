import unittest
from residency import Residency,Tier,workload
class TestResidency(unittest.TestCase):
 def make(self):return Residency({'a':100,'b':100,'c':100},Tier(200,1000),Tier(300,1000),Tier(1000,100))
 def test_initial_nvme(self):
  r=self.make();self.assertEqual(r.activate('a'),'nvme');self.assertEqual(r.bytes_nvme,100)
 def test_vram_hit(self):
  r=self.make();r.sequence(['a','a']);self.assertEqual(r.hits,1);self.assertEqual(r.bytes_pcie,100)
 def test_eviction(self):
  r=self.make();r.sequence(['a','b','c']);self.assertEqual(list(r.hot),['b','c'])
 def test_warm_reactivation(self):
  r=self.make();r.sequence(['a','b','c']);self.assertEqual(r.activate('a'),'ram');self.assertEqual(r.bytes_nvme,300)
 def test_small_vram(self):
  r=Residency({'a':200},Tier(100,1000),Tier(500,1000));r.activate('a');self.assertEqual(list(r.hot),[])
 def test_small_ram(self):
  r=Residency({'a':200},Tier(100,1000),Tier(100,1000));r.activate('a');self.assertEqual(list(r.warm),[])
 def test_missing(self):
  with self.assertRaises(KeyError):self.make().activate('missing')
 def test_invalid_size(self):
  with self.assertRaises(ValueError):Residency({'a':0})
 def test_invalid_bandwidth(self):
  with self.assertRaises(ValueError):Residency({'a':10},vram=Tier(10,0))
 def test_workload_task(self):self.assertEqual(workload([['a','b']],10,'task'),['a','b'])
 def test_workload_token(self):self.assertEqual(len(workload([['a','b']],10,'token')),20)
 def test_workload_invalid(self):
  with self.assertRaises(ValueError):workload([['a']],2,'x')
 def test_report(self):
  r=self.make();r.activate('a');self.assertEqual(r.report()['nvme_mb'],100)
 def test_lru_order(self):
  r=self.make();r.sequence(['a','b','a','c']);self.assertEqual(list(r.hot),['a','c'])
if __name__=='__main__':unittest.main()
