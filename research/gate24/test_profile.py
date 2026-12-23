import unittest
from profile_compute import run
class Tests(unittest.TestCase):
 def test_two_models(self):self.assertEqual({x['mode'] for x in run(2,4)['models']},{'dense','acf'})
 def test_params_near(self):
  a,b=run(2,4)['models'];self.assertLess(abs(a['parameters']-b['parameters'])/a['parameters'],.01)
 def test_positive_profiled_flops(self):self.assertTrue(all(x['profiler_reported_flops']>0 for x in run(2,4)['models']))
 def test_shapes(self):self.assertEqual(run(2,4)['sequence'],4)
 def test_nonzero_latency(self):self.assertTrue(all(x['median_inference_ms']>0 for x in run(2,4)['models']))
 def test_op_evidence(self):self.assertTrue(all(isinstance(x['profiler_covered_ops'],dict) for x in run(2,4)['models']))
if __name__=='__main__':unittest.main()
