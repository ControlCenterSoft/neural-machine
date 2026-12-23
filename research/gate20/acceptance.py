"""Fail-closed offline Gate20 evidence checker. Not an LLM importer."""
import hashlib,json
from pathlib import Path
REQUIRED={'model_id','revision','license_id','license_url','source_url','weights','tokenizer_sha256','reference_logits_sha256','independent_logits_sha256','max_abs_logit_error','max_allowed_error','tokenizer_parity','generation_parity','independent_runtime','real_pretrained_weights'}
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def valid_hash(x):return isinstance(x,str) and len(x)==64 and all(c in '0123456789abcdef' for c in x)
def inspect_evidence(root,evidence):
 root=Path(root).resolve(strict=True);doc=json.loads(Path(evidence).read_text())
 if set(doc)!=REQUIRED:raise ValueError('schema')
 errors=[]
 for key in ('model_id','revision','license_id','license_url','source_url','independent_runtime'):
  if not isinstance(doc[key],str) or not doc[key].strip():errors.append('missing '+key)
 if not isinstance(doc['weights'],dict) or not doc['weights']:errors.append('no weights')
 else:
  for rel,expected in doc['weights'].items():
   if not isinstance(rel,str) or Path(rel).name!=rel or not rel.endswith('.safetensors'):errors.append('invalid weights path');continue
   p=root/rel
   if not valid_hash(expected):errors.append('invalid hash')
   elif p.is_symlink() or not p.is_file():errors.append('missing/symlinked weights')
   elif sha(p)!=expected:errors.append('checksum mismatch')
 for key in ('tokenizer_sha256','reference_logits_sha256','independent_logits_sha256'):
  if not valid_hash(doc[key]):errors.append('invalid '+key)
 for key in ('tokenizer_parity','generation_parity','real_pretrained_weights'):
  if doc[key] is not True:errors.append('not demonstrated '+key)
 for key in ('max_abs_logit_error','max_allowed_error'):
  v=doc[key]
  if type(v) not in (int,float) or not 0<=v<float('inf'):errors.append('invalid '+key)
 if not errors and doc['max_abs_logit_error']>doc['max_allowed_error']:errors.append('logit tolerance exceeded')
 automated_ok=not errors
 errors+=['independent license/provenance review required','independent runtime logit artifacts must be reproduced']
 return {'accepted':False,'automated_checks_passed':automated_ok,'blocking_issues':errors,'note':'No real pretrained model imported or independently evaluated'}
