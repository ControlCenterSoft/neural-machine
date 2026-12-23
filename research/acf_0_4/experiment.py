import argparse,json,statistics,time
import torch
import torch.nn.functional as F
from model import AdaptiveRouter,count_parameters

def data(n,seq,seed,regime):
    g=torch.Generator().manual_seed(seed);x=torch.randn(n,seq,16,generator=g)
    if regime=='stationary':
        z=torch.stack([x[...,0]*x[...,1]+x[...,2].mean(1,keepdim=True),
                       x[...,3]*x[...,4]-x[...,5].mean(1,keepdim=True),
                       x[...,6]*x[...,7]+x[...,8].mean(1,keepdim=True),
                       x[...,9]*x[...,10]-x[...,11].mean(1,keepdim=True)],-1)
    elif regime=='switching':
        mid=seq//2
        a=torch.stack([x[...,0]*x[...,1],x[...,2]*x[...,3],x[...,4]*x[...,5],x[...,6]*x[...,7]],-1)
        b=torch.stack([x[...,8]*x[...,9],x[...,10]*x[...,11],x[...,12]*x[...,13],x[...,14]*x[...,15]],-1)
        z=torch.cat([a[:,:mid],b[:,mid:]],1)
    else:raise ValueError('regime')
    return x,z.argmax(-1)

def train(mode,seed,regime,steps,seq=12):
    torch.manual_seed(seed);m=AdaptiveRouter(mode=mode)
    x,y=data(256,seq,101,regime);xt,yt=data(128,seq,202,regime)
    opt=torch.optim.AdamW(m.parameters(),lr=.004);start=time.perf_counter();m.train()
    for _ in range(steps):
        idx=torch.randint(0,len(x),(32,))
        loss=F.cross_entropy(m(x[idx]).reshape(-1,4),y[idx].reshape(-1))
        opt.zero_grad();loss.backward();opt.step()
    train_s=time.perf_counter()-start;m.eval()
    with torch.inference_mode():
        pred=m(xt);acc=(pred.argmax(-1)==yt).float().mean().item()
        loss=F.cross_entropy(pred.reshape(-1,4),yt.reshape(-1)).item()
        for _ in range(5):m(xt[:8])
        times=[]
        for _ in range(25):
            t=time.perf_counter();m(xt[:8]);times.append((time.perf_counter()-t)*1000)
    return {'regime':regime,'mode':mode,'seed':seed,'steps':steps,'parameters':count_parameters(m),'accuracy':acc,'loss':loss,'train_s':train_s,'latency_ms':statistics.median(times)}

def run(steps=80,seeds=(1,2,3)):
    torch.set_num_threads(1)
    return {'scope':'synthetic classification, CPU-only, NOT LLM or Transformer benchmark','torch':torch.__version__,'results':[train(mode,seed,regime,steps) for regime in ('stationary','switching') for mode in ('task','token','hybrid','dense') for seed in seeds]}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--steps',type=int,default=80);p.add_argument('--out',default='results.json');a=p.parse_args()
    r=run(a.steps)
    with open(a.out,'w') as f:json.dump(r,f,indent=2)
    print(json.dumps(r,indent=2))
