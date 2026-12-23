import unittest,torch
from experiment import data,dense_matched,run
from acf import ACF,parameters
class Tests(unittest.TestCase):
 def test_reproducible_data(self):
  a,b=data(10,4);c,d=data(10,4);self.assertTrue(torch.equal(a,c));self.assertTrue(torch.equal(b,d))
 def test_disjoint_data(self):
  a,_=data(10,4);b,_=data(10,5);self.assertFalse(torch.equal(a,b))
 def test_dense_matching(self):
  a=ACF();b,_=dense_matched(parameters(a));self.assertLess(abs(parameters(a)-parameters(b))/parameters(a),.1)
 def test_training_finite(self):
  r=run(steps=2,seeds=(1,));self.assertEqual(len(r['results']),2)
  for x in r['results']:self.assertTrue(0<=x['accuracy']<=1)
if __name__=='__main__':unittest.main()
