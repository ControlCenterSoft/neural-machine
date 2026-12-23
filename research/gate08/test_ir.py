import unittest,numpy as np
from ir import TensorSpec as T,Node as N,Graph
class Tests(unittest.TestCase):
 def graph(self):return Graph({'x':T((2,3)),'w':T((3,4))},[N('y','matmul',('x','w'),T((2,4))),N('z','softmax',('y',),T((2,4)))],('z',))
 def test_execution(self):
  r=self.graph().run({'x':np.ones((2,3),dtype=np.float32),'w':np.ones((3,4),dtype=np.float32)});self.assertTrue(np.allclose(r['z'],.25))
 def test_dtype(self):
  with self.assertRaises(ValueError):self.graph().run({'x':np.ones((2,3)),'w':np.ones((3,4),dtype=np.float32)})
 def test_bad_shape(self):
  with self.assertRaises(ValueError):Graph({'a':T((2,3)),'b':T((4,2))},[N('c','matmul',('a','b'),T((2,2)))],('c',))
 def test_missing_dependency(self):
  with self.assertRaises(ValueError):Graph({'a':T((2,2))},[N('c','relu',('b',),T((2,2)))],('c',))
 def test_duplicate(self):
  with self.assertRaises(ValueError):Graph({'a':T((2,2))},[N('a','relu',('a',),T((2,2)))],('a',))
 def test_bad_op(self):
  with self.assertRaises(ValueError):Graph({'a':T((2,2))},[N('b','eval',('a',),T((2,2)))],('b',))
 def test_bad_dtype_spec(self):
  with self.assertRaises(ValueError):T((2,2),'float64')
 def test_add(self):
  g=Graph({'a':T((2,2)),'b':T((2,2))},[N('c','add',('a','b'),T((2,2)))],('c',));self.assertTrue(np.all(g.run({'a':np.ones((2,2),dtype=np.float32),'b':np.ones((2,2),dtype=np.float32)})['c']==2))
 def test_layernorm(self):
  g=Graph({'a':T((2,3))},[N('b','layernorm',('a',),T((2,3)))],('b',));self.assertTrue(np.allclose(g.run({'a':np.ones((2,3),dtype=np.float32)})['b'],0))
 def test_gelu(self):
  g=Graph({'a':T((2,2))},[N('b','gelu',('a',),T((2,2)))],('b',));self.assertTrue(np.isfinite(g.run({'a':np.ones((2,2),dtype=np.float32)})['b']).all())
 def test_relu(self):
  g=Graph({'a':T((2,2))},[N('b','relu',('a',),T((2,2)))],('b',));self.assertTrue(np.all(g.run({'a':-np.ones((2,2),dtype=np.float32)})['b']==0))
 def test_nonfinite(self):
  with self.assertRaises(ValueError):self.graph().run({'x':np.full((2,3),np.nan,dtype=np.float32),'w':np.ones((3,4),dtype=np.float32)})
if __name__=='__main__':unittest.main()
