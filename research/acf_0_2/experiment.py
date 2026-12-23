import json,time,statistics,argparse
import torch
from torch import nn
from acf import ACF, DenseControl, parameters

def data(n,seed):
 g=torch.Generator().manual_seed(seed)
 x=torch.randn(n,16,generator=g)
 z=torch.stack([x[:,0]*x[:,1]+.5*x[:,4], x[:,2]*x[:,3]-.5*x[:,5], x[:,6]*x[:,7]+x[:,8], x[:,9]*x[:,10]-x[:,11]],dim=1)
 return x,z.argmax(1)

def dense_matched(target):
 w=min(range(8,160),key=lambda w:abs(parameters(DenseControl(width=w))-target))
 return DenseControl(width=w),w

def train(model,x,y,xt,yt,steps,seed):
 torch.manual_seed(seed+100)
 optimizer=torch.optim.AdamW(model.parameters(),lr=.004)
 start=time.perf_counter()
 for step in range(steps):
  idx=torch.randint(0,len(x),(64,))
  loss=nn.functional.cross_entropy(model(x[idx]),y[idx])
  optimizer.zero_grad();loss.backward();optimizer.step()
 training=time.perf_counter()-start
 model.eval()
 with torch.no_grad():
  logits=model(xt);accuracy=(logits.argmax(1)==yt).float().mean().item()
  val_loss=nn.functional.cross_entropy(logits,yt).item()
  for _ in range(5):model(xt[:32])
  samples=[]
  for _ in range(25):
   t=time.perf_counter();model(xt[:32]);samples.append((time.perf_counter()-t)*1000)
 return {'accuracy':accuracy,'val_loss':val_loss,'train_s':training,'batch32_median_ms':statistics.median(samples),'batch32_p95_ms':sorted(samples)[23]}

def run(steps=120,seeds=(1,2,3)):
 torch.set_num_threads(1)
 results=[]
 for seed in seeds:
  torch.manual_seed(seed)
  x,y=data(1024,101);xt,yt=data(512,202)
  acf=ACF();dense,width=dense_matched(parameters(acf))
  for name,model in [('ACF',acf),('Dense',dense)]:
   torch.manual_seed(seed+100)
   r=train(model,x,y,xt,yt,steps,seed)
   results.append({'seed':seed,'model':name,'parameters':parameters(model),'dense_width':width if name=='Dense' else None,**r})
 return {'task':'synthetic nonlinear classification; NOT LLM evaluation','training_steps':steps,'seeds':list(seeds),'hardware':'isolated CPU; torch '+torch.__version__,'results':results}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=120);p.add_argument('--out',default='results.json');a=p.parse_args()
 r=run(a.steps)
 with open(a.out,'w') as f:json.dump(r,f,indent=2)
 print(json.dumps(r,indent=2))
