"""Neural Machine portable typed-IR v1: manifest + checksummed FP32 weights."""
import hashlib,json
from pathlib import Path
import numpy as np
from ir import Graph,Op,Spec
FORMAT="neural-machine-ir"
def digest(x):return hashlib.sha256(x).hexdigest()
def save_graph(graph,path):
 path=Path(path);path.mkdir(parents=True,exist_ok=False)
 tensors={}
 for i,(name,weight) in enumerate(sorted(graph.weights.items())):
  a=np.asarray(weight)
  if a.dtype!=np.float32 or a.ndim==0 or not np.isfinite(a).all():raise ValueError("weight")
  filename=f"w{i:04d}.npy";np.save(path/filename,a,allow_pickle=False)
  tensors[name]={"file":filename,"sha256":digest((path/filename).read_bytes()),"shape":list(a.shape),"dtype":"float32"}
 manifest={"format":FORMAT,"version":1,"inputs":{k:{"shape":list(v.shape),"dtype":v.dtype} for k,v in graph.inputs.items()},"ops":[{"name":o.name,"kind":o.kind,"inputs":list(o.inputs),"shape":list(o.shape),"attrs":list(o.attrs)} for o in graph.ops],"output":graph.output,"weights":tensors}
 raw=json.dumps(manifest,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()
 (path/"graph.json").write_bytes(raw)
 return digest(raw)
def load_graph(path):
 path=Path(path);raw=(path/"graph.json").read_bytes()
 if len(raw)>2_000_000:raise ValueError("manifest size")
 m=json.loads(raw)
 if set(m)!={"format","version","inputs","ops","output","weights"} or m["format"]!=FORMAT or m["version"]!=1:raise ValueError("schema")
 if len(m["ops"])>10000 or len(m["weights"])>10000:raise ValueError("graph size")
 weights={}
 for name,info in m["weights"].items():
  if set(info)!={"file","sha256","shape","dtype"} or info["dtype"]!="float32":raise ValueError("weight metadata")
  f=info["file"]
  if not isinstance(f,str) or not f.startswith("w") or not f.endswith(".npy") or "/" in f or "\\" in f or ".." in f:raise ValueError("path")
  blob=(path/f).read_bytes()
  if len(blob)>512_000_000 or digest(blob)!=info["sha256"]:raise ValueError("checksum")
  a=np.load(path/f,allow_pickle=False)
  if a.dtype!=np.float32 or list(a.shape)!=info["shape"] or not np.isfinite(a).all():raise ValueError("weight data")
  weights[name]=a
 inputs={k:Spec(tuple(v["shape"]),v["dtype"]) for k,v in m["inputs"].items()}
 ops=[Op(o["name"],o["kind"],tuple(o["inputs"]),tuple(o["shape"]),tuple(o["attrs"])) for o in m["ops"]]
 return Graph(inputs,ops,m["output"],weights)
