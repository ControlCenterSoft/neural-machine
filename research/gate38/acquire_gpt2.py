"""Gate38: pinned Hugging Face GPT-2 acquisition with upstream LFS digest verification.

Requires network, huggingface_hub and an explicitly trusted full commit SHA.
Never asserts independent provenance merely from a model-card license tag.
"""
import argparse,hashlib,json,re
from pathlib import Path
FILES=('config.json','model.safetensors','vocab.json','merges.txt')
COMMIT_RE=re.compile(r'^[0-9a-f]{40}$')
SHA_RE=re.compile(r'^[0-9a-f]{64}$')
def sha256(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
 return h.hexdigest()
def validate_metadata(info,revision):
 if not COMMIT_RE.fullmatch(revision):raise ValueError('full 40-character pinned revision required')
 if getattr(info,'sha',None)!=revision:raise ValueError('resolved revision differs')
 card=getattr(info,'card_data',None)
 license_id=getattr(card,'license',None) if card is not None else None
 if license_id is None:
  license_id=(getattr(info,'pipeline_tag',None) and None)
 if license_id!='mit':raise ValueError('license metadata is not MIT; manual verification required')
 siblings={s.rfilename:s for s in getattr(info,'siblings',[])}
 if any(n not in siblings for n in FILES):raise ValueError('missing checkpoint or tokenizer file')
 lfs=getattr(siblings['model.safetensors'],'lfs',None)
 expected=(lfs.get('sha256') if isinstance(lfs,dict) else getattr(lfs,'sha256',None))
 if not isinstance(expected,str) or not SHA_RE.fullmatch(expected):raise ValueError('missing upstream LFS SHA-256')
 return expected
def acquire(repo_id,revision,directory,api=None,download=None):
 if repo_id!='openai-community/gpt2':raise ValueError('only approved reference model')
 if not COMMIT_RE.fullmatch(revision):raise ValueError('pin full 40-character revision')
 if api is None or download is None:
  from huggingface_hub import HfApi,hf_hub_download
  api=api or HfApi();download=download or hf_hub_download
 info=api.model_info(repo_id,revision=revision,files_metadata=True)
 upstream_weight_sha=validate_metadata(info,revision)
 root=Path(directory).resolve();root.mkdir(parents=True,exist_ok=True)
 files={}
 for name in FILES:
  path=Path(download(repo_id=repo_id,filename=name,revision=revision,local_dir=str(root)))
  if path.is_symlink() or not path.is_file() or path.name!=name:raise ValueError('unsafe downloaded path')
  digest=sha256(path)
  if name=='model.safetensors' and digest!=upstream_weight_sha:raise ValueError('weight digest mismatch')
  files[name]={'sha256':digest,'bytes':path.stat().st_size}
 return {'status':'downloaded_and_weight_digest_verified','repo_id':repo_id,'revision':revision,
         'license_metadata':'mit','license_legal_review_complete':False,
         'upstream_lfs_weight_sha256':upstream_weight_sha,'files':files,
         'tokenizer_reference_parity_verified':False,'independent_logit_parity_verified':False,
         'warning':'Hugging Face metadata and LFS SHA are upstream assertions, not independent legal provenance verification'}
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--revision',required=True,help='Trusted full 40-character commit SHA, not a branch')
 p.add_argument('--directory',required=True);p.add_argument('--report',required=True)
 a=p.parse_args()
 result=acquire('openai-community/gpt2',a.revision,a.directory)
 Path(a.report).write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'status':result['status'],'revision':result['revision']}))
if __name__=='__main__':main()
