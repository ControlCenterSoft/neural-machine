"""Read-only local Hugging Face model preflight. No downloads or remote code."""
import hashlib,json
from pathlib import Path
def sha256_file(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
def inventory(root):
 root=Path(root).resolve(strict=True);files=[]
 for p in sorted(root.rglob('*')):
  if p.is_symlink():raise ValueError('symlink prohibited')
  if not p.is_file():continue
  rel=p.relative_to(root).as_posix()
  if rel.startswith('.') or '/.' in rel:continue
  files.append({'path':rel,'size':p.stat().st_size,'sha256':sha256_file(p)})
 return files
def check_local_model(root):
 root=Path(root)
 if not (root/'config.json').is_file():raise ValueError('missing config.json')
 if not ((root/'tokenizer.json').is_file() or (root/'tokenizer.model').is_file()):raise ValueError('missing tokenizer')
 if not list(root.glob('*.safetensors')):raise ValueError('safetensors weights required')
 if any(root.rglob('*.bin')) or any(root.rglob('*.pt')):raise ValueError('pickle weights prohibited')
 config=json.loads((root/'config.json').read_text())
 if not isinstance(config,dict) or 'model_type' not in config:raise ValueError('invalid config')
 return {'model_type':config['model_type'],'files':inventory(root)}
def parity(root,prompts,atol=1e-4,rtol=1e-4):
 """HF same-runtime double-load check; NOT independent Neural IR parity."""
 import torch
 from transformers import AutoModelForCausalLM,AutoTokenizer
 check_local_model(root)
 tok=AutoTokenizer.from_pretrained(str(root),local_files_only=True,trust_remote_code=False)
 a=AutoModelForCausalLM.from_pretrained(str(root),local_files_only=True,trust_remote_code=False,torch_dtype=torch.float32).eval()
 b=AutoModelForCausalLM.from_pretrained(str(root),local_files_only=True,trust_remote_code=False,torch_dtype=torch.float32).eval()
 out=[]
 with torch.inference_mode():
  for prompt in prompts:
   ids=tok(prompt,return_tensors='pt')['input_ids']
   x=a(ids).logits;y=b(ids).logits
   out.append({'prompt':prompt,'token_ids':ids[0].tolist(),'max_abs_logit_error':(x-y).abs().max().item(),'allclose':bool(torch.allclose(x,y,atol=atol,rtol=rtol)),'argmax_equal':bool(torch.equal(x.argmax(-1),y.argmax(-1)))})
 return {'warning':'same-framework double-load consistency only; not independent Neural IR','results':out}
