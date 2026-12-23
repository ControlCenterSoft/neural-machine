"""Neural IR Gate08: typed DAG reference executor, NumPy CPU only."""
from dataclasses import dataclass
import numpy as np
from math import erf
@dataclass(frozen=True)
class TensorSpec:
 shape: tuple
 dtype: str='float32'
 def __post_init__(self):
  if not self.shape or any(type(x)!=int or x<=0 for x in self.shape):raise ValueError('shape')
  if self.dtype!='float32':raise ValueError('dtype')
@dataclass(frozen=True)
class Node:
 name: str
 op: str
 inputs: tuple
 spec: TensorSpec
class Graph:
 def __init__(self,inputs,nodes,outputs):
  self.inputs=dict(inputs);self.nodes=list(nodes);self.outputs=tuple(outputs);self.validate()
 def validate(self):
  known=dict(self.inputs)
  for n in self.nodes:
   if n.name in known:raise ValueError('duplicate')
   if n.op not in ('add','matmul','relu','softmax','layernorm','gelu'):raise ValueError('op')
   if any(k not in known for k in n.inputs):raise ValueError('dependency')
   shapes=[known[k].shape for k in n.inputs]
   if n.op=='add':
    if len(shapes)!=2 or shapes[0]!=shapes[1] or n.spec.shape!=shapes[0]:raise ValueError('add')
   elif n.op=='matmul':
    if len(shapes)!=2 or any(len(s)!=2 for s in shapes) or shapes[0][1]!=shapes[1][0] or n.spec.shape!=(shapes[0][0],shapes[1][1]):raise ValueError('matmul')
   elif len(shapes)!=1 or shapes[0]!=n.spec.shape:raise ValueError('unary')
   known[n.name]=n.spec
  if not self.outputs or any(k not in known for k in self.outputs):raise ValueError('outputs')
 def run(self,feeds):
  if set(feeds)!=set(self.inputs):raise ValueError('feeds')
  state={}
  for k,s in self.inputs.items():
   a=np.asarray(feeds[k])
   if a.shape!=s.shape or str(a.dtype)!=s.dtype:raise ValueError('input')
   state[k]=a
  for n in self.nodes:
   a=[state[k] for k in n.inputs]
   if n.op=='add':r=a[0]+a[1]
   elif n.op=='matmul':r=a[0]@a[1]
   elif n.op=='relu':r=np.maximum(a[0],0)
   elif n.op=='softmax':
    e=np.exp(a[0]-a[0].max(-1,keepdims=True));r=e/e.sum(-1,keepdims=True)
   elif n.op=='layernorm':
    x=a[0];r=(x-x.mean(-1,keepdims=True))/np.sqrt(x.var(-1,keepdims=True)+1e-5)
   else:
    x=a[0];r=.5*x*(1+np.vectorize(erf,otypes=[np.float32])(x/np.sqrt(2)))
   r=np.asarray(r,dtype=np.float32)
   if r.shape!=n.spec.shape or not np.isfinite(r).all():raise ValueError('result')
   state[n.name]=r
  return {k:state[k] for k in self.outputs}
