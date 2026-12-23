import unittest,sys
from pathlib import Path
import numpy as np
import torch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'gate09'))
from gate09 import train
from ir import lower_tiny,Op,Graph
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.m,cls.x,cls.y=train(100)
  cls.w={k:v.detach().numpy().copy() for k,v in cls.m.state_dict().items()}
 def parity(self,b,t):
  ids=self.x[:b,:t] if t<=self.x.shape[1] else torch.randint(0,32,(b,t),generator=torch.Generator().manual_seed(99))
  graph=lower_tiny(self.w,self.m.config,b,t)
  pos=np.broadcast_to(np.arange(t,dtype=np.int64),(b,t)).copy()
  result=graph.run({'ids':ids.numpy(),'position_ids':pos})
  with torch.no_grad():reference=self.m(ids).numpy()
  self.assertLess(float(np.max(np.abs(result-reference))),1e-4)
  self.assertTrue(np.array_equal(result.argmax(-1),reference.argmax(-1)))
 def test_single(self):self.parity(1,1)
 def test_batch(self):self.parity(3,7)
 def test_full(self):self.parity(2,12)
 def test_long(self):self.parity(1,32)
 def test_bad_shape(self):
  g=lower_tiny(self.w,self.m.config,1,3)
  with self.assertRaises(ValueError):g.run({'ids':np.ones((1,2),dtype=np.int64),'position_ids':np.ones((1,3),dtype=np.int64)})
 def test_bad_dtype(self):
  g=lower_tiny(self.w,self.m.config,1,3)
  with self.assertRaises(ValueError):g.run({'ids':np.ones((1,3),dtype=np.float32),'position_ids':np.ones((1,3),dtype=np.int64)})
 def test_bad_dependency(self):
  g=lower_tiny(self.w,self.m.config,1,3);ops=g.ops.copy()
  ops[0]=Op('token','embedding',('missing',),(1,3,32),('tok.weight',))
  with self.assertRaises(ValueError):Graph(g.inputs,ops,g.output,self.w)
 def test_bad_spec(self):
  g=lower_tiny(self.w,self.m.config,1,3);ops=g.ops.copy()
  ops[0]=Op('token','embedding',('ids',),(1,3,31),('tok.weight',))
  with self.assertRaises(ValueError):Graph(g.inputs,ops,g.output,self.w)
if __name__=='__main__':unittest.main()
