"""Gate21 corrected native ACF: differentiable top-2 and causal first-token routing."""
import json,time,statistics
import torch
from torch import nn
import torch.nn.functional as F
TEXT=('The machine reads a question and checks the evidence before it answers. '
'A useful answer distinguishes a measured result from a hopeful prediction. '
'The model can store knowledge outside its weights, but it must retrieve the right facts. '
'A fast processor is not enough when memory transfer is the bottleneck. '
'We test each claim on data that the model did not see during training. '
'The system should recover after a failure and protect stored information. ')*25
CHARS=sorted(set(TEXT));VOCAB=len(CHARS);ENC={c:i for i,c in enumerate(CHARS)}
DATA=torch.tensor([ENC[c] for c in TEXT],dtype=torch.long)
class Block(nn.Module):
 def __init__(self,width=32,heads=4,mode='dense'):
  super().__init__();self.mode=mode;self.ln1=nn.LayerNorm(width);self.attn=nn.MultiheadAttention(width,heads,batch_first=True);self.ln2=nn.LayerNorm(width)
  if mode=='dense':self.ff=nn.Sequential(nn.Linear(width,64),nn.GELU(),nn.Linear(64,width))
  else:
   self.router=nn.Linear(width,4)
   self.experts=nn.ModuleList([nn.Sequential(nn.Linear(width,32),nn.GELU(),nn.Linear(32,width)) for _ in range(4)])
 def forward(self,x):
  t=x.size(1);m=torch.ones(t,t,dtype=torch.bool,device=x.device).triu(1)
  y=self.ln1(x);a,_=self.attn(y,y,y,attn_mask=m,need_weights=False);x=x+a;y=self.ln2(x)
  if self.mode=='dense':return x+self.ff(y)
  logits=self.router(y[:,0,:]);values,indices=logits.topk(2,-1)
  gates=F.softmax(values,-1);out=torch.zeros_like(y)
  for i,expert in enumerate(self.experts):
   rows,slots=(indices==i).nonzero(as_tuple=True)
   if rows.numel():out.index_add_(0,rows,expert(y[rows])*gates[rows,slots,None,None])
  return x+out
class Model(nn.Module):
 def __init__(self,mode,width=32):
  super().__init__();self.embed=nn.Embedding(VOCAB,width);self.pos=nn.Embedding(32,width)
  self.block=Block(width,mode=mode);self.norm=nn.LayerNorm(width);self.head=nn.Linear(width,VOCAB)
 def forward(self,x):
  z=self.embed(x)+self.pos(torch.arange(x.shape[1],device=x.device));return self.head(self.norm(self.block(z)))
def sample(segment,batch,seq,g):
 starts=torch.randint(0,len(segment)-seq-1,(batch,),generator=g)
 z=segment[starts[:,None]+torch.arange(seq+1)];return z[:,:-1],z[:,1:]
def run(steps=120,seeds=(1,2,3)):
 torch.set_num_threads(1);cutoff=int(len(DATA)*.8);train=DATA[:cutoff];valid=DATA[cutoff:];records=[]
 for seed in seeds:
  for mode in ('dense','acf'):
   torch.manual_seed(seed);g=torch.Generator().manual_seed(seed+100);model=Model(mode);opt=torch.optim.AdamW(model.parameters(),lr=.003)
   start=time.perf_counter();model.train()
   for _ in range(steps):
    x,y=sample(train,16,24,g);loss=F.cross_entropy(model(x).reshape(-1,VOCAB),y.reshape(-1));opt.zero_grad();loss.backward();opt.step()
   train_s=time.perf_counter()-start;model.eval()
   with torch.inference_mode():
    vg=torch.Generator().manual_seed(999);x,y=sample(valid,64,24,vg);logits=model(x)
    loss=F.cross_entropy(logits.reshape(-1,VOCAB),y.reshape(-1)).item();acc=(logits.argmax(-1)==y).float().mean().item()
    for _ in range(5):model(x[:8])
    times=[]
    for _ in range(20):
     t=time.perf_counter();model(x[:8]);times.append((time.perf_counter()-t)*1000)
   records.append(dict(seed=seed,mode=mode,parameters=sum(p.numel() for p in model.parameters()),validation_loss=loss,validation_accuracy=acc,train_seconds=train_s,latency_batch8_ms=statistics.median(times)))
 return dict(scope='CPU synthetic repeated text with train/validation leakage; top-2 differentiable routing; not a language benchmark',steps=steps,records=records)
if __name__=='__main__':print(json.dumps(run(),indent=2))
