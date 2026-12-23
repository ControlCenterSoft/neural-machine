import unittest
import torch
from gate09 import train,parity,dataset
class TestGate09(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.model,cls.x,cls.y=train(100)
 def test_trained_parity(self):
  for b,t in ((1,1),(3,7),(2,12)):
   r=parity(self.model,self.x[:b,:t]);self.assertLess(r['max_abs_logit_error'],1e-4);self.assertTrue(r['token_match'])
 def test_causality(self):
  a=self.x[:1,:7].clone();b=a.clone();b[:,-1]=(b[:,-1]+1)%32
  with torch.no_grad():self.assertTrue(torch.allclose(self.model(a)[:,:-1],self.model(b)[:,:-1],atol=1e-5))
 def test_training_accuracy(self):
  with torch.no_grad():accuracy=(self.model(self.x).argmax(-1)==self.y).float().mean().item()
  self.assertGreater(accuracy,.5)
 def test_data_deterministic(self):
  a,b=dataset(4,5,11);c,d=dataset(4,5,11);self.assertTrue(torch.equal(a,c));self.assertTrue(torch.equal(b,d))
if __name__=='__main__':unittest.main()
