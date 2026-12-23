"""Gate10 typed ordered TinyGPT graph. NumPy CPU reference; trained-weight parity locally tested."""
from dataclasses import dataclass
import numpy as np
from scipy.special import erf
@dataclass(frozen=True)
class Spec:
 shape:tuple
 dtype:str='float32'
@dataclass(frozen=True)
class Op:
 name:str
 kind:str
 inputs:tuple
 shape:tuple
 attrs:tuple=()
class Graph:
 def __init__(self,inputs,ops,output,weights):
  self.inputs=dict(inputs);self.ops=list(ops);self.output=output;self.weights=weights;self.validate()
 def validate(self):
  known={k:v.shape for k,v in self.inputs.items()}
  for o in self.ops:
   if o.name in known or o.kind not in ('embedding','add','norm','linear','attention','gelu'):raise ValueError('op')
   if any(k not in known for k in o.inputs):raise ValueError('dependency')
   shapes=[known[k] for k in o.inputs];a=o.attrs;w=self.weights
   if o.kind=='embedding':
    if len(shapes)!=1 or a[0] not in w:raise ValueError('embedding')
    expected=shapes[0]+(w[a[0]].shape[1],)
   elif o.kind=='add':
    if len(shapes)!=2 or shapes[0]!=shapes[1]:raise ValueError('add')
    expected=shapes[0]
   elif o.kind=='linear':
    if len(shapes)!=1 or shapes[0][-1]!=w[a[0]].shape[1]:raise ValueError('linear')
    expected=shapes[0][:-1]+(w[a[0]].shape[0],)
   elif o.kind=='attention':
    if len(shapes)!=1 or shapes[0][-1]%int(a[0]):raise ValueError('attention')
    expected=shapes[0]
   else:
    if len(shapes)!=1:raise ValueError('unary')
    expected=shapes[0]
   if expected!=o.shape:raise ValueError('shape')
   known[o.name]=o.shape
  if self.output not in known:raise ValueError('output')
 def run(self,feeds):
  if set(feeds)!=set(self.inputs):raise ValueError('feeds')
  state={}
  for k,s in self.inputs.items():
   x=np.asarray(feeds[k])
   if x.shape!=s.shape or str(x.dtype)!=s.dtype:raise ValueError('input')
   state[k]=x
  w=self.weights
  for o in self.ops:
   x=[state[k] for k in o.inputs];a=o.attrs
   if o.kind=='embedding':r=w[a[0]][x[0]]
   elif o.kind=='add':r=x[0]+x[1]
   elif o.kind=='norm':
    z=x[0];mu=z.mean(-1,keepdims=True)
    r=(z-mu)/np.sqrt(((z-mu)**2).mean(-1,keepdims=True)+1e-5)*w[a[0]]+w[a[1]]
   elif o.kind=='linear':r=x[0]@w[a[0]].T+(w[a[1]] if a[1] else 0)
   elif o.kind=='gelu':r=.5*x[0]*(1+erf(x[0]/np.sqrt(2)))
   else:
    heads=int(a[0]);p=a[1];z=x[0];b,t,d=z.shape;hd=d//heads
    qkv=z@w[p+'attn.in_proj_weight'].T+w[p+'attn.in_proj_bias']
    q,k,v=[z.reshape(b,t,heads,hd).transpose(0,2,1,3) for z in np.split(qkv,3,-1)]
    s=q@k.transpose(0,1,3,2)/np.sqrt(hd)
    s=np.where(np.triu(np.ones((t,t),bool),1)[None,None],-1e30,s)
    e=np.exp(s-s.max(-1,keepdims=True));probs=e/e.sum(-1,keepdims=True)
    y=(probs@v).transpose(0,2,1,3).reshape(b,t,d)
    r=y@w[p+'attn.out_proj.weight'].T+w[p+'attn.out_proj.bias']
   r=np.asarray(r,dtype=np.float32)
   if r.shape!=o.shape or not np.isfinite(r).all():raise ValueError('result')
   state[o.name]=r
  return state[self.output]
def lower_tiny(weights,config,batch,seq):
 d=config['d'];v=config['v'];heads=config['h'];ops=[]
 def add(name,kind,inputs,shape,attrs=()):
  ops.append(Op(name,kind,tuple(inputs),tuple(shape),tuple(attrs)));return name
 h=add('token','embedding',['ids'],(batch,seq,d),('tok.weight',))
 p=add('pos','embedding',['position_ids'],(batch,seq,d),('pos.weight',))
 h=add('initial','add',[h,p],(batch,seq,d))
 for i in range(config['n']):
  p=f'blocks.{i}.'
  n=add(f'n1_{i}','norm',[h],(batch,seq,d),(p+'ln1.weight',p+'ln1.bias'))
  a=add(f'attn_{i}','attention',[n],(batch,seq,d),(heads,p,'causal'))
  h=add(f'res_attn_{i}','add',[h,a],(batch,seq,d))
  n=add(f'n2_{i}','norm',[h],(batch,seq,d),(p+'ln2.weight',p+'ln2.bias'))
  f=add(f'ff1_{i}','linear',[n],(batch,seq,4*d),(p+'fc1.weight',p+'fc1.bias'))
  f=add(f'gelu_{i}','gelu',[f],(batch,seq,4*d))
  f=add(f'ff2_{i}','linear',[f],(batch,seq,d),(p+'fc2.weight',p+'fc2.bias'))
  h=add(f'res_ff_{i}','add',[h,f],(batch,seq,d))
 h=add('final_norm','norm',[h],(batch,seq,d),('ln.weight','ln.bias'))
 h=add('logits','linear',[h],(batch,seq,v),('head.weight',''))
 return Graph({'ids':Spec((batch,seq),'int64'),'position_ids':Spec((batch,seq),'int64')},ops,h,weights)
