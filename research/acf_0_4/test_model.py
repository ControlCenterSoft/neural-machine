import unittest,torch
from model import AdaptiveRouter,count_parameters
from experiment import data,train
class Tests(unittest.TestCase):
 def setUp(self):torch.manual_seed(7);self.x=torch.randn(3,5,16)
 def test_shapes(self):
  for mode in ('task','token','hybrid','dense'):self.assertEqual(tuple(AdaptiveRouter(mode=mode)(self.x).shape),(3,5,4))
 def test_dispatch_sparse(self):
  for mode in ('task','token','hybrid'):
   _,s=AdaptiveRouter(mode=mode)(self.x,True);self.assertEqual(s['dispatches'],30)
 def test_dispatch_dense(self):
  _,s=AdaptiveRouter(mode='dense')(self.x,True);self.assertEqual(s['dispatches'],60)
 def test_grad(self):
  for mode in ('task','token','hybrid','dense'):
   m=AdaptiveRouter(mode=mode);m(self.x).square().mean().backward();self.assertIsNotNone(m.encoder.weight.grad)
 def test_hybrid_gate_grad(self):
  m=AdaptiveRouter(mode='hybrid');m(self.x).square().mean().backward();self.assertIsNotNone(m.change_gate[0].weight.grad)
 def test_invalid_mode(self):
  with self.assertRaises(ValueError):AdaptiveRouter(mode='unknown')
 def test_invalid_topk(self):
  with self.assertRaises(ValueError):AdaptiveRouter(top_k=5)
 def test_invalid_input(self):
  with self.assertRaises(ValueError):AdaptiveRouter()(self.x[0])
 def test_repro_data(self):
  for regime in ('stationary','switching'):
   a,b=data(3,8,7,regime);c,d=data(3,8,7,regime);self.assertTrue(torch.equal(a,c));self.assertTrue(torch.equal(b,d))
 def test_different_regimes(self):
  a,_=data(3,8,7,'stationary');b,_=data(3,8,7,'switching');self.assertTrue(torch.equal(a,b))
 def test_params(self):self.assertGreater(count_parameters(AdaptiveRouter()),0)
 def test_train_smoke(self):
  r=train('hybrid',1,'stationary',2);self.assertTrue(0<=r['accuracy']<=1)
if __name__=='__main__':unittest.main()
