import unittest
from math import isinf
from research.bandwidth_budget import Hardware, optimistic_ceiling_tps, maximum_bytes_per_token, feasible_capacity, available_weight_vram

class BandwidthBudgetTests(unittest.TestCase):
 def test_vram_ceiling(self): self.assertAlmostEqual(optimistic_ceiling_tps(6),185/6)
 def test_disk_ceiling(self): self.assertAlmostEqual(optimistic_ceiling_tps(0,0.5),7)
 def test_pcie_bottleneck(self): self.assertAlmostEqual(optimistic_ceiling_tps(4,0,1),12)
 def test_overlap_optimistic(self): self.assertAlmostEqual(optimistic_ceiling_tps(6,0.5,0.2),7)
 def test_30tps_disk(self): self.assertAlmostEqual(maximum_bytes_per_token(30)["nvme_gb"],3.5/30)
 def test_15tps_vram(self): self.assertAlmostEqual(maximum_bytes_per_token(15)["vram_gb"],185/15)
 def test_capacity_valid(self): self.assertTrue(feasible_capacity(8,220,400))
 def test_capacity_ram(self): self.assertFalse(feasible_capacity(8,300,400))
 def test_capacity_vram(self): self.assertFalse(feasible_capacity(20,220,400))
 def test_reserve(self): self.assertEqual(available_weight_vram(),18)
 def test_negative(self):
  with self.assertRaises(ValueError): optimistic_ceiling_tps(-1)
 def test_zero_target(self):
  with self.assertRaises(ValueError): maximum_bytes_per_token(0)
 def test_zero_work(self): self.assertTrue(isinf(optimistic_ceiling_tps(0)))
 def test_bandwidth_invalid(self):
  with self.assertRaises(ValueError): optimistic_ceiling_tps(1,hw=Hardware(effective_vram_gbs=0))
if __name__=="__main__":unittest.main()
