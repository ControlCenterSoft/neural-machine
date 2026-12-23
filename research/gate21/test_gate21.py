import unittest,torch
from gate21 import Model,VOCAB,run
class Tests(unittest.TestCase):
 def test_router_gradient(self):
  torch.manual_seed(1);m=Model('acf');x=torch.randint(0,VOCAB,(12,10));m(x).square().mean().backward()
  g=m.block.router.weight.grad
  self.assertIsNotNone(g);self.assertGreater(g.abs().sum().item(),0)
 def test_router_updates(self):
  torch.manual_seed(2);m=Model('acf');o=torch.optim.AdamW(m.parameters(),lr=.01);x=torch.randint(0,VOCAB,(16,10));w=m.block.router.weight.detach().clone()
  for _ in range(3):
   o.zero_grad();m(x).square().mean().backward();o.step()
  self.assertGreater((m.block.router.weight-w).abs().sum().item(),0)
 def test_causality(self):
  for mode in ('dense','acf'):
   torch.manual_seed(1);m=Model(mode).eval();x=torch.randint(0,VOCAB,(3,10));y=x.clone();y[:,-1]=(y[:,-1]+1)%VOCAB
   with torch.no_grad():self.assertTrue(torch.allclose(m(x)[:,:-1],m(y)[:,:-1],atol=1e-5))
 def test_shape(self):
  for mode in ('dense','acf'):self.assertEqual(tuple(Model(mode)(torch.zeros(2,7,dtype=torch.long)).shape),(2,7,VOCAB))
 def test_smoke(self):self.assertEqual(len(run(steps=2,seeds=(1,))['records']),2)
if __name__=='__main__':unittest.main()
