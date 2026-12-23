import unittest,torch
from experiment import Model,VOCAB,DATA,sample,run
class Tests(unittest.TestCase):
 def test_shapes(self):
  for mode in ('dense','acf'):self.assertEqual(tuple(Model(mode)(torch.zeros(2,7,dtype=torch.long)).shape),(2,7,VOCAB))
 def test_causal(self):
  for mode in ('dense','acf'):
   m=Model(mode).eval();a=torch.randint(0,VOCAB,(1,8));b=a.clone();b[:,-1]=(b[:,-1]+1)%VOCAB
   with torch.no_grad():self.assertTrue(torch.allclose(m(a)[:,:-1],m(b)[:,:-1],atol=1e-5))
 def test_gradient(self):
  for mode in ('dense','acf'):
   m=Model(mode);m(torch.randint(0,VOCAB,(3,6))).square().mean().backward();self.assertIsNotNone(m.embed.weight.grad)
 def test_sample(self):
  x,y=sample(DATA,4,8,torch.Generator().manual_seed(4));self.assertTrue(torch.equal(x[:,1:],y[:,:-1]))
 def test_repeat(self):
  a=run(steps=2,seeds=(1,));b=run(steps=2,seeds=(1,))
  self.assertEqual([(r['mode'],r['validation_loss']) for r in a['records']],[(r['mode'],r['validation_loss']) for r in b['records']])
 def test_vocab(self):self.assertGreater(VOCAB,20)
 def test_two_modes(self):self.assertEqual({r['mode'] for r in run(steps=2,seeds=(1,))['records']},{'dense','acf'})
if __name__=='__main__':unittest.main()
