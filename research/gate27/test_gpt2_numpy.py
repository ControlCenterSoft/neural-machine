"""Numerical parity against independently implemented PyTorch GPT-2 operators."""
import tempfile,unittest
from pathlib import Path
import numpy as np,torch
import torch.nn.functional as F
from safetensors.numpy import save_file
from gpt2_numpy import forward,greedy,load_model
CFG={'model_type':'gpt2','activation_function':'gelu_new','n_embd':16,'n_head':4,'n_layer':2,'n_positions':16,'vocab_size':31,'layer_norm_epsilon':1e-5}
def weights(seed=7):
 rng=np.random.default_rng(seed);d=CFG['n_embd'];v=CFG['vocab_size'];w={}
 def add(key,shape,unit=False):w[key]=np.ones(shape,dtype=np.float32) if unit else (rng.normal(0,.04,shape).astype(np.float32))
 add('transformer.wte.weight',(v,d));add('transformer.wpe.weight',(16,d))
 for i in range(CFG['n_layer']):
  p=f'transformer.h.{i}.'
  for ln in ('ln_1','ln_2'):
   add(p+ln+'.weight',(d,),True);add(p+ln+'.bias',(d,))
  for name,shape in [('attn.c_attn',(d,3*d)),('attn.c_proj',(d,d)),('mlp.c_fc',(d,4*d)),('mlp.c_proj',(4*d,d))]:
   add(p+name+'.weight',shape);add(p+name+'.bias',(shape[1],))
 add('transformer.ln_f.weight',(d,),True);add('transformer.ln_f.bias',(d,))
 return w
def reference(w,c,ids):
 def tensor(k):return torch.tensor(w[k],dtype=torch.float32)
 def norm(x,p):return F.layer_norm(x,(x.shape[-1],),tensor(p+'.weight'),tensor(p+'.bias'),eps=c['layer_norm_epsilon'])
 def linear(x,p):return x@tensor(p+'.weight')+tensor(p+'.bias')
 b,t=ids.shape;d=c['n_embd'];h=c['n_head']
 x=tensor('transformer.wte.weight')[ids]+tensor('transformer.wpe.weight')[torch.arange(t)]
 for i in range(c['n_layer']):
  p=f'transformer.h.{i}.';y=norm(x,p+'ln_1');q,k,v=linear(y,p+'attn.c_attn').chunk(3,dim=-1)
  def split(z):return z.reshape(b,t,h,d//h).permute(0,2,1,3)
  q,k,v=map(split,(q,k,v));scores=q@k.transpose(-1,-2)/(d//h)**.5
  scores=scores.masked_fill(torch.ones(t,t,dtype=torch.bool).triu(1),-1e30)
  a=(scores.softmax(-1)@v).permute(0,2,1,3).reshape(b,t,d)
  x=x+linear(a,p+'attn.c_proj')
  y=norm(x,p+'ln_2');x=x+linear(F.gelu(linear(y,p+'mlp.c_fc'),approximate='tanh'),p+'mlp.c_proj')
 x=norm(x,'transformer.ln_f')
 return (x@tensor('transformer.wte.weight').T).detach().numpy()
class Tests(unittest.TestCase):
 def setUp(self):self.w=weights()
 def test_parity(self):
  ids=np.array([[1,2,3,4],[5,4,3,2]])
  got=forward(self.w,CFG,ids);ref=reference(self.w,CFG,torch.tensor(ids))
  self.assertLess(float(np.max(np.abs(got-ref))),1e-4)
 def test_prefix_causality(self):
  a=np.array([[1,2,3,4]]);b=np.array([[1,2,3,9]])
  self.assertTrue(np.allclose(forward(self.w,CFG,a)[:,:3],forward(self.w,CFG,b)[:,:3],atol=1e-5))
 def test_greedy(self):self.assertEqual(len(greedy(self.w,CFG,[1,2],3)),5)
 def test_context_limit(self):
  with self.assertRaises(ValueError):forward(self.w,CFG,np.ones((1,17),dtype=int))
 def test_bad_ids(self):
  with self.assertRaises(ValueError):forward(self.w,CFG,np.array([[100]]))
 def test_bad_heads(self):
  c=dict(CFG,n_head=3)
  with self.assertRaises(ValueError):forward(self.w,c,np.array([[1]]))
 def test_file_roundtrip(self):
  import json
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'config.json').write_text(json.dumps(CFG));save_file(self.w,str(p/'model.safetensors'))
   c,w=load_model(p);self.assertLess(float(np.max(np.abs(forward(w,c,[[1,2]])-forward(self.w,CFG,[[1,2]])))),1e-6)
 def test_reject_other_arch(self):
  import json
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'config.json').write_text(json.dumps(dict(CFG,model_type='llama')))
   with self.assertRaises(ValueError):load_model(p)
if __name__=='__main__':unittest.main()
