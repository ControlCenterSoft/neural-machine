import unittest,torch
from task_routing import TaskRoutedACF,TokenRoutedACF
from benchmark import data,run
class TestRouting(unittest.TestCase):
 def setUp(self):
  torch.manual_seed(10);self.x=torch.randn(3,5,16)
 def test_shapes(self):
  for cls in (TaskRoutedACF,TokenRoutedACF):self.assertEqual(tuple(cls()(self.x).shape),(3,5,4))
 def test_task_dispatch(self):
  _,s=TaskRoutedACF()(self.x,True);self.assertEqual(s["expert_assignments"],6)
 def test_token_dispatch(self):
  _,s=TokenRoutedACF()(self.x,True);self.assertEqual(s["expert_assignments"],30)
 def test_task_decisions(self):
  _,s=TaskRoutedACF()(self.x,True);self.assertEqual(s["routing_decisions"],3)
 def test_token_decisions(self):
  _,s=TokenRoutedACF()(self.x,True);self.assertEqual(s["routing_decisions"],15)
 def test_gradients(self):
  for cls in (TaskRoutedACF,TokenRoutedACF):
   m=cls();m(self.x).square().mean().backward();self.assertIsNotNone(m.keys.grad)
 def test_bad_shape(self):
  with self.assertRaises(ValueError):TaskRoutedACF()(self.x[0])
 def test_invalid_k(self):
  with self.assertRaises(ValueError):TaskRoutedACF(top_k=5)
 def test_data_deterministic(self):
  a,b=data(3,5,10);c,d=data(3,5,10);self.assertTrue(torch.equal(a,c));self.assertTrue(torch.equal(b,d))
 def test_train_smoke(self):
  self.assertEqual(len(run(steps=2,seeds=(1,),seq=3)["results"]),2)
if __name__=="__main__":unittest.main()
