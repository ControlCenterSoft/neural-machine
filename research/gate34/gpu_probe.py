"""Gate34 bounded GPU transfer benchmark; no GPU => explicit skip."""
import argparse,json,statistics

MAX_MIB=64
MAX_REPEATS=20
def validate(mebibytes,repeats):
 if type(mebibytes) is not int or not 1<=mebibytes<=MAX_MIB:raise ValueError('mib must be integer in 1..64')
 if type(repeats) is not int or not 1<=repeats<=MAX_REPEATS:raise ValueError('repeats must be integer in 1..20')

def _elapsed_ms(torch,operation):
 start=torch.cuda.Event(enable_timing=True);end=torch.cuda.Event(enable_timing=True)
 start.record();operation();end.record();end.synchronize()
 return start.elapsed_time(end)

def run(mebibytes=8,repeats=5,torch_module=None):
 validate(mebibytes,repeats)
 if torch_module is None:
  try:import torch as torch_module
  except ImportError:return {'status':'skipped','reason':'torch not installed','gpu_measured':False}
 torch=torch_module
 if not torch.cuda.is_available():return {'status':'skipped','reason':'CUDA not available','gpu_measured':False}
 device=torch.device('cuda:0');props=torch.cuda.get_device_properties(device)
 count=mebibytes*1024*1024//4
 host=torch.empty(count,dtype=torch.float32,pin_memory=True);host.fill_(1.)
 dest_host=torch.empty_like(host,pin_memory=True)
 gpu=torch.empty(count,dtype=torch.float32,device=device)
 h2d=[];d2h=[];compute=[]
 try:
  for _ in range(3):
   gpu.copy_(host,non_blocking=True);dest_host.copy_(gpu,non_blocking=True);gpu.add_(1.)
  torch.cuda.synchronize(device)
  for _ in range(repeats):
   h2d.append(_elapsed_ms(torch,lambda:gpu.copy_(host,non_blocking=True)))
   d2h.append(_elapsed_ms(torch,lambda:dest_host.copy_(gpu,non_blocking=True)))
   compute.append(_elapsed_ms(torch,lambda:gpu.add_(1.)))
  gpu.copy_(host,non_blocking=True);dest_host.copy_(gpu,non_blocking=True)
  torch.cuda.synchronize(device)
  if not bool(torch.all(dest_host==host)):raise ValueError('GPU roundtrip mismatch')
 finally:del gpu,host,dest_host
 size_gib=mebibytes/1024.
 def summary(samples):
  median=statistics.median(samples)
  return {'samples_ms':samples,'median_ms':median,'effective_gib_s':size_gib/(median/1000)}
 return {'status':'measured','gpu_measured':True,'gpu_name':props.name,
         'total_vram_bytes':props.total_memory,'payload_mib':mebibytes,'repeats':repeats,
         'host_to_device':summary(h2d),'device_to_host':summary(d2h),
         'inplace_gpu_add':{'samples_ms':compute,'median_ms':statistics.median(compute)},
         'warnings':['CUDA event stream time, not Python end-to-end latency',
                     'Pinned memory and PCIe affect effective transfer rates',
                     'In-place add is not LLM token generation',
                     'No concurrent CPU/GPU or NVMe-to-GPU measurement',
                     'No GPU temperature/power cap enforced by this probe']}
def main():
 p=argparse.ArgumentParser();p.add_argument('--mib',type=int,default=8)
 p.add_argument('--repeats',type=int,default=5);p.add_argument('--out',required=True)
 a=p.parse_args();result=run(a.mib,a.repeats)
 with open(a.out,'w',encoding='utf-8') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
