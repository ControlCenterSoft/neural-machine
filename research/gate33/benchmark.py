"""Gate33: bounded, non-destructive CPU/RAM/filesystem benchmark.

Measurements are local to the executing machine. No claim of NVMe or GPU access.
"""
import argparse,json,os,platform,statistics,tempfile,time
from pathlib import Path
import numpy as np

def measure_cpu(size=256,repeats=5):
 if not 16<=size<=1024 or not 1<=repeats<=100:raise ValueError('bounds')
 rng=np.random.default_rng(42)
 a=rng.standard_normal((size,size),dtype=np.float32)
 b=rng.standard_normal((size,size),dtype=np.float32)
 samples=[]
 for _ in range(repeats):
  t=time.perf_counter();c=a@b;elapsed=time.perf_counter()-t
  if not np.isfinite(c).all():raise ValueError('nonfinite result')
  samples.append({'seconds':elapsed,'gflops_est':(2*size**3)/elapsed/1e9})
 return {'matrix_n':size,'samples':samples,'median_gflops_est':statistics.median(s['gflops_est'] for s in samples),'note':'NumPy matmul on current CPU, not Neural Machine inference'}

def measure_ram(mebibytes=32,repeats=5):
 if not 1<=mebibytes<=256 or not 1<=repeats<=100:raise ValueError('bounds')
 n=mebibytes*1024*1024
 source=np.arange(n,dtype=np.uint8);dest=np.empty_like(source);samples=[]
 for _ in range(repeats):
  t=time.perf_counter();np.copyto(dest,source);elapsed=time.perf_counter()-t
  if not np.array_equal(source,dest):raise ValueError('copy mismatch')
  samples.append({'seconds':elapsed,'gib_per_s':n/elapsed/2**30})
 return {'mib':mebibytes,'samples':samples,'median_gib_per_s':statistics.median(s['gib_per_s'] for s in samples),'note':'single array copy; cache effects; not full DRAM bandwidth'}

def measure_fs(directory=None,mebibytes=8,repeats=3):
 if not 1<=mebibytes<=128 or not 1<=repeats<=50:raise ValueError('bounds')
 base=Path(directory or tempfile.gettempdir()).resolve(strict=True)
 if not base.is_dir():raise ValueError('not directory')
 payload=os.urandom(mebibytes*1024*1024)
 results=[]
 with tempfile.TemporaryDirectory(prefix='neural-machine-gate33-',dir=base) as tmp:
  for i in range(repeats):
   target=Path(tmp)/f'probe-{i}.bin'
   t=time.perf_counter()
   with target.open('wb') as f:f.write(payload);f.flush();os.fsync(f.fileno())
   write=time.perf_counter()-t
   t=time.perf_counter();received=target.read_bytes();read=time.perf_counter()-t
   if received!=payload:raise ValueError('filesystem mismatch')
   results.append({'write_fsync_s':write,'read_s':read,'write_mib_s':mebibytes/write,'read_mib_s':mebibytes/read})
 return {'mib':mebibytes,'samples':results,'median_write_mib_s':statistics.median(r['write_mib_s'] for r in results),'median_read_mib_s':statistics.median(r['read_mib_s'] for r in results),'note':'temporary-file write+fsync and likely cached read; NOT proven NVMe physical throughput'}

def gpu_status():
 try:
  import torch
  if not torch.cuda.is_available():return {'available':False,'reason':'CUDA unavailable to current process'}
  device=torch.cuda.get_device_properties(0)
  return {'available':True,'device':device.name,'total_memory_bytes':device.total_memory}
 except (ImportError,RuntimeError) as e:return {'available':False,'reason':str(e)}

def run(directory=None,cpu_n=256,ram_mib=32,fs_mib=8,repeats=3):
 return {'environment':{'host':platform.node(),'os':platform.platform(),'python':platform.python_version(),'numpy':np.__version__},'cpu':measure_cpu(cpu_n,repeats),'ram':measure_ram(ram_mib,repeats),'filesystem':measure_fs(directory,fs_mib,repeats),'gpu':gpu_status(),'warnings':['Only this execution environment was measured','Filesystem reads may be cached; cannot identify NVMe from this test','No PCIe/RAM-to-VRAM timing if GPU unavailable','No pretrained LLM or tokens/sec measured']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--directory');p.add_argument('--cpu-n',type=int,default=256);p.add_argument('--ram-mib',type=int,default=32);p.add_argument('--fs-mib',type=int,default=8);p.add_argument('--repeats',type=int,default=3);a=p.parse_args()
 data=run(a.directory,a.cpu_n,a.ram_mib,a.fs_mib,a.repeats)
 Path(a.out).write_text(json.dumps(data,indent=2)+'\n')
 print(json.dumps(data,indent=2))
