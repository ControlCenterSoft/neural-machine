"""CPU operator-level compute audit of Gate22; torch.profiler counts supported ops only."""
import argparse,json,sys,time,statistics
from pathlib import Path
import torch
from torch.profiler import profile,ProfilerActivity
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'gate22'))
from experiment import Model,params

def best_dense_ff():
    target=params(Model('acf'))
    return min(range(16,256),key=lambda width:abs(params(Model('dense',ff=width))-target))
def measure(mode,batch=8,seq=24,repeats=5):
 torch.manual_seed(24);model=Model(mode,ff=best_dense_ff()).eval();ids=torch.randint(0,128,(batch,seq))
 with torch.inference_mode():
  for _ in range(5):model(ids)
  samples=[]
  for _ in range(repeats):
   t=time.perf_counter();model(ids);samples.append((time.perf_counter()-t)*1000)
  with profile(activities=[ProfilerActivity.CPU],record_shapes=True,with_flops=True) as p:model(ids)
 events=p.key_averages()
 ops={e.key:{'count':e.count,'profiled_flops':e.flops} for e in events if e.flops or e.key in ('aten::nonzero','aten::index_add_','aten::topk','aten::scaled_dot_product_attention')}
 return {'mode':mode,'parameters':params(model),'batch':batch,'sequence':seq,'median_inference_ms':statistics.median(samples),'profiler_reported_flops':sum(e.flops for e in events),'profiler_covered_ops':ops}
def run(batch=8,seq=24):
 torch.set_num_threads(1)
 return {'scope':'untrained Gate22 architecture CPU operator audit, NOT training FLOPs or complete FLOPs','torch':torch.__version__,'batch':batch,'sequence':seq,'models':[measure(m,batch,seq) for m in ('dense','acf')],'limitations':['torch.profiler with_flops counts only supported operators','No training backward FLOP count','CPU time not GPU prediction','Routing dynamic dispatch depends on batch selection']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',default='results.json');p.add_argument('--batch',type=int,default=8);p.add_argument('--seq',type=int,default=24);a=p.parse_args()
 if a.batch<1 or a.seq<1 or a.seq>32:raise ValueError('invalid shape')
 result=run(a.batch,a.seq);Path(a.out).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
