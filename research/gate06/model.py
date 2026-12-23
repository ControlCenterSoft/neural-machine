import json
from pathlib import Path
import numpy as np
import torch
from torch import nn

class Block(nn.Module):
 def __init__(self,w,h):
  super().__init__();self.n1=nn.LayerNorm(w);self.attn=nn.MultiheadAttention(w,h,batch_first=True,dropout=0);self.n2=nn.LayerNorm(w);self.ff=nn.Sequential(nn.Linear(w,4*w),nn.GELU(),nn.Linear(4*w,w))
 def forward(self,x):
  t=x.size(1);m=torch.ones(t,t,dtype=torch.bool,device=x.device).triu(1);y=self.n1(x);a,_=self.attn(y,y,y,attn_mask=m,need_weights=False);x=x+a;return x+self.ff(self.n2(x))

class TinyGPT(nn.Module):
 def __init__(self,vocab=32,width=32,heads=4,layers=2,max_seq=32):
  super().__init__();self.config=dict(vocab=vocab,width=width,heads=heads,layers=layers,max_seq=max_seq)
  self.token=nn.Embedding(vocab,width);self.pos=nn.Embedding(max_seq,width);self.blocks=nn.ModuleList([Block(width,heads) for _ in range(layers)]);self.norm=nn.LayerNorm(width);self.head=nn.Linear(width,vocab,bias=False)
 def forward(self,t):
  if t.ndim!=2 or not 1<=t.size(1)<=self.config['max_seq']:raise ValueError('sequence shape')
  if t.dtype!=torch.long:raise TypeError('token dtype')
  x=self.token(t)+self.pos(torch.arange(t.size(1),device=t.device))
  for block in self.blocks:x=block(x)
  return self.head(self.norm(x))
 @torch.no_grad()
 def generate(self,prompt,steps):
  self.eval();out=prompt.clone()
  for _ in range(steps):out=torch.cat([out,self(out[:,-self.config['max_seq']:])[:,-1].argmax(-1,keepdim=True)],1)
  return out

def export_nmb(model,path):
 path=Path(path);path.mkdir(parents=True,exist_ok=True)
 manifest={'format':'neural-machine-bridge-tinygpt','version':1,'architecture':'TinyGPT','config':model.config,'tensors':{}}
 arrays={}
 for key,value in model.state_dict().items():
  arr=value.detach().cpu().contiguous().numpy()
  if arr.dtype!=np.float32:raise TypeError(key)
  arrays[key]=arr;manifest['tensors'][key]={'shape':list(arr.shape),'dtype':'float32'}
 np.savez(path/'weights.npz',**arrays)
 (path/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True),encoding='utf-8')
 return manifest

def import_nmb(path):
 path=Path(path);manifest=json.loads((path/'manifest.json').read_text(encoding='utf-8'))
 if (manifest.get('format'),manifest.get('version'),manifest.get('architecture'))!=('neural-machine-bridge-tinygpt',1,'TinyGPT'):raise ValueError('unsupported manifest')
 cfg=manifest['config']
 if set(cfg)!=set(('vocab','width','heads','layers','max_seq')) or not all(type(v) is int and 0<v<=4096 for v in cfg.values()):raise ValueError('config')
 if cfg['width']%cfg['heads'] or cfg['layers']>32:raise ValueError('dimensions')
 model=TinyGPT(**cfg);expected=model.state_dict()
 if set(manifest['tensors'])!=set(expected):raise ValueError('inventory')
 with np.load(path/'weights.npz',allow_pickle=False) as arrays:
  if set(arrays.files)!=set(expected):raise ValueError('inventory')
  weights={}
  for key,original in expected.items():
   arr=arrays[key];info=manifest['tensors'][key]
   if arr.dtype!=np.float32 or list(arr.shape)!=list(original.shape) or info!={'shape':list(arr.shape),'dtype':'float32'}:raise ValueError('tensor '+key)
   weights[key]=torch.from_numpy(arr.copy())
 model.load_state_dict(weights,strict=True);return model.eval()
