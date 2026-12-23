import unittest,torch
from experiment import Model,params,sample,encode,TRAIN_DOCS,TEST_DOCS,run,VOCAB
class Tests(unittest.TestCase):
 def test_no_document_overlap(self):self.assertFalse(set(TRAIN_DOCS)&set(TEST_DOCS))
 def test_sample(self):
  x,y=sample(encode(TRAIN_DOCS),4,24,torch.Generator().manual_seed(4));self.assertTrue(torch.equal(x[:,1:],y[:,:-1]))
 def test_param_match(self):
  a=params(Model('acf'));b=params(Model('dense'));self.assertLess(abs(a-b)/a,.01)
 def test_router_gradient(self):
  m=Model('acf');m(torch.randint(0,VOCAB,(12,10))).square().mean().backward();self.assertGreater(m.block.router.weight.grad.abs().sum().item(),0)
 def test_causality(self):
  for mode in ('acf','dense'):
   m=Model(mode).eval();x=torch.randint(0,VOCAB,(2,10));y=x.clone();y[:,-1]=(y[:,-1]+1)%VOCAB
   with torch.no_grad():self.assertTrue(torch.allclose(m(x)[:,:-1],m(y)[:,:-1],atol=1e-5))
 def test_shape(self):self.assertEqual(tuple(Model('acf')(torch.ones(2,7,dtype=torch.long)).shape),(2,7,VOCAB))
 def test_smoke(self):self.assertEqual(len(run(steps=2,seeds=(1,))['records']),2)
if __name__=='__main__':unittest.main()
