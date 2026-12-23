"""Independent NumPy forward executor for Gate06 TinyGPT. No torch dependency."""
import numpy as np
from math import erf
def linear(x,w,b=None):return x@w.T if b is None else x@w.T+b
def norm(x,w,b):
 m=x.mean(-1,keepdims=True);v=((x-m)**2).mean(-1,keepdims=True)
 return (x-m)/np.sqrt(v+1e-5)*w+b
def gelu(x):return .5*x*(1+np.vectorize(erf,otypes=[np.float32])(x/np.sqrt(2)))
def softmax(x):
 e=np.exp(x-x.max(-1,keepdims=True));return e/e.sum(-1,keepdims=True)
def forward(tokens,weights,config):
 t=np.asarray(tokens,dtype=np.int64)
 if t.ndim!=2 or not 1<=t.shape[1]<=config['max_seq']:raise ValueError('invalid token shape')
 if t.min()<0 or t.max()>=config['vocab']:raise ValueError('token out of range')
 w=weights;B,T=t.shape;D=config['width'];H=config['heads'];dh=D//H
 x=w['token.weight'][t]+w['pos.weight'][np.arange(T)][None,:,:]
 for i in range(config['layers']):
  p=f'blocks.{i}.'
  y=norm(x,w[p+'norm1.weight'],w[p+'norm1.bias'])
  q,k,v=np.split(linear(y,w[p+'attn.in_proj_weight'],w[p+'attn.in_proj_bias']),3,-1)
  q=q.reshape(B,T,H,dh).transpose(0,2,1,3)
  k=k.reshape(B,T,H,dh).transpose(0,2,1,3)
  v=v.reshape(B,T,H,dh).transpose(0,2,1,3)
  scores=q@k.transpose(0,1,3,2)/np.sqrt(dh)
  scores=np.where(np.triu(np.ones((T,T),dtype=bool),1)[None,None,:,:],-np.inf,scores)
  a=(softmax(scores)@v).transpose(0,2,1,3).reshape(B,T,D)
  x=x+linear(a,w[p+'attn.out_proj.weight'],w[p+'attn.out_proj.bias'])
  y=norm(x,w[p+'norm2.weight'],w[p+'norm2.bias'])
  y=gelu(linear(y,w[p+'ff.0.weight'],w[p+'ff.0.bias']))
  x=x+linear(y,w[p+'ff.2.weight'],w[p+'ff.2.bias'])
 return linear(norm(x,w['norm.weight'],w['norm.bias']),w['head.weight'])
