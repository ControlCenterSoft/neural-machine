import argparse,json,time,statistics
import torch
from torch import nn
from task_routing import TaskRoutedACF,TokenRoutedACF

def data(n,seq,seed):
    g=torch.Generator().manual_seed(seed)
    x=torch.randn(n,seq,16,generator=g)
    glob=x.mean(1)
    z=torch.stack([x[...,0]*x[...,1]+glob[:,None,2],x[...,2]*x[...,3]-glob[:,None,4],x[...,5]*x[...,6]+glob[:,None,7],x[...,8]*x[...,9]-glob[:,None,10]],dim=-1)
    return x,z.argmax(-1)

def train(model,x,y,xt,yt,steps,seed):
    torch.manual_seed(seed+500);opt=torch.optim.AdamW(model.parameters(),lr=.004)
    start=time.perf_counter()
    for _ in range(steps):
        idx=torch.randint(0,len(x),(32,))
        loss=nn.functional.cross_entropy(model(x[idx]).reshape(-1,4),y[idx].reshape(-1))
        opt.zero_grad();loss.backward();opt.step()
    training=time.perf_counter()-start
    model.eval()
    with torch.no_grad():
        logits=model(xt)
        accuracy=(logits.argmax(-1)==yt).float().mean().item()
        loss=nn.functional.cross_entropy(logits.reshape(-1,4),yt.reshape(-1)).item()
        for _ in range(5):model(xt[:8])
        times=[]
        for _ in range(35):
            t=time.perf_counter();model(xt[:8]);times.append((time.perf_counter()-t)*1000)
    return {"accuracy":accuracy,"loss":loss,"training_s":training,"batch8_median_ms":statistics.median(times),"batch8_p95_ms":sorted(times)[33]}

def run(steps=120,seeds=(1,2,3),seq=12):
    torch.set_num_threads(1)
    x,y=data(256,seq,101);xt,yt=data(128,seq,202)
    results=[]
    for seed in seeds:
        for cls in (TaskRoutedACF,TokenRoutedACF):
            torch.manual_seed(seed);m=cls()
            metrics=train(m,x,y,xt,yt,steps,seed)
            _,stats=m(xt[:8],True)
            results.append({"seed":seed,"model":cls.__name__,"parameters":sum(p.numel() for p in m.parameters()),**stats,**metrics})
    return {"scope":"synthetic sequence classification; NOT LLM or GPU benchmark","sequence_length":seq,"steps":steps,"seeds":list(seeds),"torch":torch.__version__,"results":results}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--steps",type=int,default=120);p.add_argument("--output",default="results.json");a=p.parse_args()
    r=run(a.steps)
    with open(a.output,"w") as f:json.dump(r,f,indent=2)
    print(json.dumps(r,indent=2))
