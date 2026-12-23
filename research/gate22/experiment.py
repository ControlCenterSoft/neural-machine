"""Gate22: independent English sentences, causal ACF versus dense reference, CPU."""
import json,time,statistics,torch
from torch import nn
import torch.nn.functional as F
TRAIN_DOCS=['The amber satellite crossed the northern horizon before sunrise.','Engineers inspected the ceramic shield after the thermal cycle.','The river station measured rainfall during the autumn storm.','A careful researcher verifies each number against the original log.','The navigation computer stores a checksum for every new packet.','Technicians replaced the pressure sensor during routine maintenance.','The laboratory recorded the mass of each sample before testing.','A secure system rejects instructions found inside untrusted documents.','The cooling system transfers heat through a sealed copper loop.','The operator confirmed the calibration date in the equipment register.']
TEST_DOCS=['A distant observatory detected a faint signal near the eastern ridge.','Scientists compared two instruments under controlled conditions.','The backup controller recovered its state after an unexpected restart.','A mechanical pump delivered water to the isolated research chamber.']
VOCAB=128
def encode(docs):return [torch.tensor([ord(c) for c in s],dtype=torch.long) for s in docs]
def sample(docs,batch,seq,g):
 picks=torch.randint(len(docs),(batch,),generator=g);windows=[]
 for i in picks.tolist():
  d=docs[i];start=torch.randint(len(d)-seq,(1,),generator=g).item();windows.append(d[start:start+seq+1])
 z=torch.stack(windows);return z[:,:-1],z[:,1:]
class Block(nn.Module):
 def __init__(self,mode,ff=132):
  super().__init__();self.mode=mode;self.n1=nn.LayerNorm(32);self.attn=nn.MultiheadAttention(32,4,batch_first=True);self.n2=nn.LayerNorm(32)
  if mode=='dense':self.ff=nn.Sequential(nn.Linear(32,ff),nn.GELU(),nn.Linear(ff,32))
  else:
   self.router=nn.Linear(32,4);self.experts=nn.ModuleList([nn.Sequential(nn.Linear(32,32),nn.GELU(),nn.Linear(32,32)) for _ in range(4)])
 def forward(self,x):
  t=x.size(1);m=torch.ones(t,t,dtype=torch.bool,device=x.device).triu(1);z=self.n1(x);a,_=self.attn(z,z,z,attn_mask=m,need_weights=False);x=x+a;z=self.n2(x)
  if self.mode=='dense':return x+self.ff(z)
  val,idx=self.router(z[:,0]).topk(2,-1);gate=F.softmax(val,-1);out=torch.zeros_like(z)
  for i,e in enumerate(self.experts):
   row,slot=(idx==i).nonzero(as_tuple=True)
   if row.numel():out.index_add_(0,row,e(z[row])*gate[row,slot,None,None])
  return x+out
class Model(nn.Module):
 def __init__(self,mode,ff=132):
  super().__init__();self.embed=nn.Embedding(VOCAB,32);self.pos=nn.Embedding(32,32);self.block=Block(mode,ff);self.norm=nn.LayerNorm(32);self.head=nn.Linear(32,VOCAB)
 def forward(self,x):
  h=self.embed(x)+self.pos(torch.arange(x.shape[1],device=x.device));return self.head(self.norm(self.block(h)))
def params(m):return sum(p.numel() for p in m.parameters())
def run(steps=160,seeds=(1,2,3)):
 torch.set_num_threads(1);train=encode(TRAIN_DOCS);test=encode(TEST_DOCS);records=[]
 for seed in seeds:
  for mode in ('dense','acf'):
   torch.manual_seed(seed);g=torch.Generator().manual_seed(seed+600);m=Model(mode);opt=torch.optim.AdamW(m.parameters(),lr=.002);start=time.perf_counter()
   for _ in range(steps):
    x,y=sample(train,16,24,g);loss=F.cross_entropy(m(x).reshape(-1,VOCAB),y.reshape(-1));opt.zero_grad();loss.backward();opt.step()
   duration=time.perf_counter()-start;m.eval()
   with torch.inference_mode():
    gval=torch.Generator().manual_seed(999);x,y=sample(test,64,24,gval);z=m(x);loss=F.cross_entropy(z.reshape(-1,VOCAB),y.reshape(-1)).item();acc=(z.argmax(-1)==y).float().mean().item()
    for _ in range(5):m(x[:8])
    times=[]
    for _ in range(25):
     start=time.perf_counter();m(x[:8]);times.append((time.perf_counter()-start)*1000)
   records.append(dict(seed=seed,mode=mode,parameters=params(m),heldout_loss=loss,heldout_accuracy=acc,training_s=duration,batch8_median_ms=statistics.median(times)))
 return {'scope':'distinct original held-out English documents; CPU; no pretrained model; active FLOPs unmatched','steps':steps,'records':records}
if __name__=='__main__':print(json.dumps(run(),indent=2))
