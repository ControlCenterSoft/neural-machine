import unittest
import torch
from acf import ACF,DenseControl,AssociativeMemory,parameters
class TestACF(unittest.TestCase):
 def setUp(self):
  torch.manual_seed(7);self.m=ACF();self.x=torch.randn(11,16)
 def test_shape(self): self.assertEqual(tuple(self.m(self.x).shape),(11,4))
 def test_sparse_dispatch(self):
  _,s=self.m(self.x,True);self.assertEqual(s["dispatches"],22);self.assertEqual(sum(s["expert_counts"]),22)
 def test_top1(self):
  _,s=ACF(top_k=1)(self.x,True);self.assertEqual(s["dispatches"],11)
 def test_gradient(self):
  self.m(self.x).square().mean().backward()
  self.assertIsNotNone(self.m.encoder.weight.grad);self.assertIsNotNone(self.m.memory.values.grad)
 def test_train_step(self):
  opt=torch.optim.Adam(self.m.parameters(),lr=.001)
  self.m(self.x).square().mean().backward();opt.step()
  self.assertTrue(torch.isfinite(self.m(self.x)).all())
 def test_invalid_k(self):
  with self.assertRaises(ValueError): ACF(top_k=5)
 def test_batch1(self): self.assertEqual(tuple(self.m(self.x[:1]).shape),(1,4))
 def test_dense_shape(self): self.assertEqual(tuple(DenseControl()(self.x).shape),(11,4))
 def test_param_count(self): self.assertGreater(parameters(self.m),0)
 def test_memory_shape(self): self.assertEqual(tuple(AssociativeMemory(8,32)(torch.randn(3,32)).shape),(3,32))
 def test_reproducibility(self):
  torch.manual_seed(5);a=ACF();torch.manual_seed(5);b=ACF()
  self.assertTrue(torch.equal(a(self.x),b(self.x)))
 def test_backward_batch1(self): self.m(self.x[:1]).sum().backward()
if __name__=="__main__":unittest.main()
