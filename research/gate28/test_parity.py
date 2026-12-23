"""Gate28 reproducible independent NumPy vs PyTorch GPT-2 parity.

Run from repository root:
PYTHONPATH=research/gate27:research/gate28 python -m unittest -v research/gate28/test_parity.py
"""
import unittest
import numpy as np
import torch
import torch.nn.functional as F
from gpt2_numpy import forward
C={'n_embd':16,'n_head':4,'n_layer':2,'n_positions':16,'vocab_size':31,'layer_norm_epsilon':1e-5}
def weights(seed=7):
 rng=np.random.default_rng(seed);d=16;w={}
 def add(k,shape,one=False):w[k]=np.ones(shape,dtype=np.float32) if one else rng.normal(0,.04,shape).astype(np.float32)
 add('transformer.wte.weight',(31,d));add('transformer.wpe.weight',(16,d))
 for i in range(2):
  p=f'transformer.h.{i}.'
  for n in ('ln_1','ln_2'):
   add(p+n+'.weight',(d,),True);add(p+n+'.bias',(d,))
  for n,shape in [('attn.c_attn',(d,3*d)),('attn.c_proj',(d,d)),('mlp.c_fc',(d,4*d)),('mlp.c_proj',(4*d,d))]:
   add(p+n+'.weight',shape);add(p+n+'.bias',(shape[1],))
 add('transformer.ln_f.weight',(d,),True);add('transformer.ln_f.bias',(d,))
 return w
def reference(w,ids):
 def t(k):return torch.from_numpy(w[k])
 def norm(x,p):return F.layer_norm(x,(x.shape[-1],),t(p+'.weight'),t(p+'.bias'),1e-5)
 def lin(x,p):return x@t(p+'.weight')+t(p+'.bias')
 b,s=ids.shape;d=16;h=4;x=t('transformer.wte.weight')[ids]+t('transformer.wpe.weight')[torch.arange(s)]
 for i in range(2):
  p=f'transformer.h.{i}.';y=norm(x,p+'ln_1');q,k,v=lin(y,p+'attn.c_attn').chunk(3,-1)
  def split(z):return z.reshape(b,s,h,d//h).permute(0,2,1,3)
  q,k,v=map(split,(q,k,v));scores=q@k.transpose(-1,-2)/2
  scores=scores.masked_fill(torch.ones(s,s,dtype=torch.bool).triu(1),-1e30)
  a=(scores.softmax(-1)@v).permute(0,2,1,3).reshape(b,s,d)
  x=x+lin(a,p+'attn.c_proj');y=norm(x,p+'ln_2')
  x=x+lin(F.gelu(lin(y,p+'mlp.c_fc'),approximate='tanh'),p+'mlp.c_proj')
 x=norm(x,'transformer.ln_f')
 return (x@t('transformer.wte.weight').T).detach().numpy()
class Test(unittest.TestCase):
 def setUp(self):self.w=weights();torch.set_num_threads(1)
 def test_parity(self):
  ids=np.array([[1,2,3,4],[5,4,3,2]])
  self.assertLess(np.max(np.abs(forward(self.w,C,ids)-reference(self.w,torch.from_numpy(ids)))),1e-4)
 def test_prefix(self):
  a=np.array([[1,2,3,4]]);b=np.array([[1,2,3,9]])
  self.assertTrue(np.allclose(forward(self.w,C,a)[:,:3],forward(self.w,C,b)[:,:3],atol=1e-5))
 def test_bad_ids(self):
  with self.assertRaises(ValueError):forward(self.w,C,[[99]])
 def test_context(self):
  with self.assertRaises(ValueError):forward(self.w,C,np.ones((1,17),dtype=int))
 def test_head(self):
  with self.assertRaises(ValueError):forward(self.w,dict(C,n_head=3),[[1]])
 def test_multi_seed(self):
  for seed in range(4):
   w=weights(seed);ids=np.array([[1,2,3,4,5]])
   self.assertLess(np.max(np.abs(forward(w,C,ids)-reference(w,torch.from_numpy(ids)))),1e-4)
if __name__=='__main__':unittest.main()
