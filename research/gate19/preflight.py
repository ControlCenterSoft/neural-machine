"""Gate19 offline Safetensors preflight; does not execute or import a pretrained LLM."""
import hashlib,json
from pathlib import Path
from safetensors import safe_open
FORBIDDEN={'.bin','.pt','.pth','.pkl','.pickle','.py'}
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
def load_json(path,limit):
 if path.stat().st_size>limit:raise ValueError('oversized JSON')
 return json.loads(path.read_text(encoding='utf-8'))
def inspect(root,expected_sha256=None):
 root=Path(root).resolve(strict=True)
 if not root.is_dir():raise ValueError('not a directory')
 for p in root.rglob('*'):
  if p.is_symlink():raise ValueError('symlink prohibited')
  if p.is_file() and p.suffix.lower() in FORBIDDEN:raise ValueError('unsafe serialized or executable file')
 cfg=root/'config.json'
 if not cfg.is_file():raise ValueError('missing config')
 config=load_json(cfg,1024*1024)
 if not isinstance(config,dict) or not isinstance(config.get('model_type'),str):raise ValueError('invalid config')
 if not ((root/'tokenizer.json').is_file() or (root/'tokenizer.model').is_file()):raise ValueError('missing tokenizer')
 index=root/'model.safetensors.index.json'
 if index.exists():
  idx=load_json(index,8*1024*1024)
  wm=idx.get('weight_map') if isinstance(idx,dict) else None
  if not isinstance(wm,dict) or not wm:raise ValueError('invalid shard index')
  names=set(wm.values())
  if any(not isinstance(s,str) or Path(s).name!=s or not s.endswith('.safetensors') for s in names):raise ValueError('unsafe shard path')
  shards=[root/s for s in sorted(names)]
 else:
  wm=None;shards=sorted(root.glob('*.safetensors'))
 if not shards or any(not p.is_file() for p in shards):raise ValueError('missing weights')
 tensors={};inventory=[]
 for p in shards:
  with safe_open(str(p),framework='np',device='cpu') as reader:
   keys=list(reader.keys())
   if not keys:raise ValueError('empty shard')
   for k in keys:
    if k in tensors:raise ValueError('duplicate tensor')
    a=reader.get_tensor(k)
    if a.size==0:raise ValueError('empty tensor')
    tensors[k]={'shape':list(a.shape),'dtype':str(a.dtype),'shard':p.name}
  inventory.append({'file':p.name,'bytes':p.stat().st_size,'sha256':digest(p)})
 if wm is not None:
  if set(wm)!=set(tensors) or any(tensors[k]['shard']!=v for k,v in wm.items()):raise ValueError('shard index mismatch')
 if expected_sha256 is not None and {x['file']:x['sha256'] for x in inventory}!=expected_sha256:raise ValueError('checksum mismatch')
 return {'model_type':config['model_type'],'tensor_count':len(tensors),'shards':inventory,'tensors':tensors,'tokenizer_present':True,'license_verified':False,'pretrained_provenance_verified':False,'independent_neural_ir_parity_verified':False}
