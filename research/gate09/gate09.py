"""Trained TinyGPT reference and independent NumPy inference. CPU research only."""
import json,math
from pathlib import Path
import numpy as np
from scipy.special import erf
import torch
from torch import nn
import torch.nn.functional as F

class Block(nn.Module):
 def __init__(self,d=32,h=4):
  super().__init__();self.ln1=nn.LayerNorm(d);self.attn=nn.MultiheadAttention(d,h,batch_first=True,dropout=0)
  self.ln2=nn.LayerNorm(d);self.fc1=nn.Linear(d,4*d);self.fc2=nn.Linear(4*d,d)
 def forward(self,x):
  t=x.size(1);mask=torch.ones(t,t,dtype=torch.bool,device=x.device).triu(1)
  z=self.ln1(x);a,_=self.attn(z,z,z,attn_mask=mask,need_weights=False)
  x=x+a;return x+self.fc2(F.gelu(self.fc1(self.ln2(x))))
class Tiny(nn.Module):
 def __init__(self,v=32,d=32,h=4,n=2,max_seq=32):
  super().__init__();self.config=dict(v=v,d=d,h=h,n=n,max_seq=max_seq)
  self.tok=nn.Embedding(v,d);self.pos=nn.Embedding(max_seq,d)
  self.blocks=nn.ModuleList([Block(d,h) for _ in range(n)])
  self.ln=nn.LayerNorm(d);self.head=nn.Linear(d,v,bias=False)
 def forward(self,ids):
  x=self.tok(ids)+self.pos(torch.arange(ids.size(1),device=ids.device))
  for b in self.blocks:x=b(x)
  return self.head(self.ln(x))
def norm(x,w,b):
 mu=x.mean(-1,keepdims=True);return (x-mu)/np.sqrt(((x-mu)**2).mean(-1,keepdims=True)+1e-5)*w+b
def softmax(x):
 e=np.exp(x-x.max(-1,keepdims=True));return e/e.sum(-1,keepdims=True)
def numpy_forward(ids,w,c):
 ids=np.asarray(ids,dtype=np.int64);B,T=ids.shape;D=c['d'];H=c['h'];dh=D//H
 x=w['tok.weight'][ids]+w['pos.weight'][np.arange(T)][None,:,:]
 for i in range(c['n']):
  p=f'blocks.{i}.'
  z=norm(x,w[p+'ln1.weight'],w[p+'ln1.bias'])
  qkv=z@w[p+'attn.in_proj_weight'].T+w[p+'attn.in_proj_bias']
  q,k,v=[a.reshape(B,T,H,dh).transpose(0,2,1,3) for a in np.split(qkv,3,axis=-1)]
  scores=q@k.transpose(0,1,3,2)/np.sqrt(dh)
  scores=np.where(np.triu(np.ones((T,T),dtype=bool),1)[None,None,:,:],-1e30,scores)
  a=(softmax(scores)@v).transpose(0,2,1,3).reshape(B,T,D)
  x=x+(a@w[p+'attn.out_proj.weight'].T+w[p+'attn.out_proj.bias'])
  z=norm(x,w[p+'ln2.weight'],w[p+'ln2.bias'])
  y=z@w[p+'fc1.weight'].T+w[p+'fc1.bias']
  y=.5*y*(1+erf(y/np.sqrt(2)))
  x=x+(y@w[p+'fc2.weight'].T+w[p+'fc2.bias'])
 return norm(x,w['ln.weight'],w['ln.bias'])@w['head.weight'].T
def dataset(n,seq,seed):
 g=torch.Generator().manual_seed(seed)
 start=torch.randint(0,32,(n,1),generator=g);step=torch.randint(1,5,(n,1),generator=g)
 z=(start+step*torch.arange(seq+1))%32
 return z[:,:-1].long(),z[:,1:].long()
def train(steps=100):
 torch.manual_seed(7);torch.set_num_threads(1)
 m=Tiny();opt=torch.optim.AdamW(m.parameters(),lr=.003)
 x,y=dataset(512,12,101);xt,yt=dataset(128,12,202)
 for _ in range(steps):
  idx=torch.randint(0,512,(32,));z=m(x[idx])
  loss=F.cross_entropy(z.reshape(-1,32),y[idx].reshape(-1))
  opt.zero_grad();loss.backward();opt.step()
 return m.eval(),xt,yt
def parity(m,ids):
 w={k:v.detach().numpy().copy() for k,v in m.state_dict().items()}
 with torch.no_grad():ref=m(ids).numpy()
 got=numpy_forward(ids.numpy(),w,m.config)
 return {'max_abs_logit_error':float(np.max(np.abs(ref-got))),'token_match':bool(np.array_equal(ref.argmax(-1),got.argmax(-1)))}
if __name__=='__main__':
 m,x,y=train();r=parity(m,x[:3,:7])
 with torch.no_grad():r['heldout_accuracy']=float((m(x).argmax(-1)==y).float().mean())
 r['parameters']=sum(p.numel() for p in m.parameters())
 r['scope']='Trained synthetic TinyGPT CPU PyTorch vs NumPy; NOT native GPU or external LLM'
 print(json.dumps(r,indent=2));Path('results.json').write_text(json.dumps(r,indent=2))
