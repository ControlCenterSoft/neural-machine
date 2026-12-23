"""Gate32: independently compare local GPT-2 checkpoint NumPy logits to PyTorch."""
import argparse,json
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from gpt2_numpy import forward
from runtime import Runtime,manifest
def reference(weights,config,ids):
 def w(name):return torch.from_numpy(np.ascontiguousarray(weights[name])).float()
 def norm(x,p):return F.layer_norm(x,(x.shape[-1],),w(p+'.weight'),w(p+'.bias'),float(config.get('layer_norm_epsilon',1e-5)))
 def lin(x,p):return x@w(p+'.weight')+w(p+'.bias')
 ids=torch.as_tensor(ids,dtype=torch.long);batch,seq=ids.shape;dim=int(config['n_embd']);heads=int(config['n_head'])
 x=w('transformer.wte.weight')[ids]+w('transformer.wpe.weight')[torch.arange(seq)]
 for i in range(int(config['n_layer'])):
  p=f'transformer.h.{i}.'
  q,k,v=lin(norm(x,p+'ln_1'),p+'attn.c_attn').chunk(3,-1)
  def split(z):return z.reshape(batch,seq,heads,dim//heads).permute(0,2,1,3)
  q,k,v=map(split,(q,k,v))
  scores=q@k.transpose(-1,-2)/(dim//heads)**.5
  scores=scores.masked_fill(torch.ones(seq,seq,dtype=torch.bool).triu(1),-1e30)
  attn=(scores.softmax(-1)@v).permute(0,2,1,3).reshape(batch,seq,dim)
  x=x+lin(attn,p+'attn.c_proj')
  hidden=lin(norm(x,p+'ln_2'),p+'mlp.c_fc')
  x=x+lin(F.gelu(hidden,approximate='tanh'),p+'mlp.c_proj')
 return (norm(x,'transformer.ln_f')@w('transformer.wte.weight').T).detach().numpy()
def compare(root,prompts,atol=1e-4,max_tokens=128):
 if not prompts or not all(isinstance(p,str) and p for p in prompts):raise ValueError('nonempty prompts required')
 if atol<=0 or not np.isfinite(atol):raise ValueError('invalid tolerance')
 torch.set_num_threads(1)
 runtime=Runtime(root,expected=manifest(root));config,weights=runtime.config,runtime.weights
 if config.get('activation_function','gelu_new')!='gelu_new':raise ValueError('unsupported activation')
 if config.get('scale_attn_by_inverse_layer_idx',False) or config.get('reorder_and_upcast_attn',False):raise ValueError('unsupported attention configuration')
 records=[]
 for prompt in prompts:
  ids=runtime.encode(prompt)
  if not ids:raise ValueError('empty encoded prompt')
  if len(ids)>min(max_tokens,int(config['n_positions'])):raise ValueError('prompt exceeds evaluation budget')
  with torch.inference_mode():
   independent=forward(weights,config,np.array([ids],dtype=np.int64))
   baseline=reference(weights,config,np.array([ids],dtype=np.int64))
  if independent.shape!=baseline.shape:raise ValueError('logit shape mismatch')
  error=float(np.max(np.abs(independent.astype(np.float64)-baseline.astype(np.float64))))
  records.append({'prompt':prompt,'tokens':len(ids),'max_abs_error':error,'argmax_equal':bool(np.array_equal(independent.argmax(-1),baseline.argmax(-1))),'passed':bool(np.isfinite(error) and error<=atol)})
 checks=manifest(root)
 return {'model_type':config['model_type'],'weight_sha256':checks['model.safetensors'],'tokenizer_sha256':{k:v for k,v in checks.items() if k in ('vocab.json','merges.txt')},'tolerance':atol,'records':records,'all_passed':all(r['passed'] for r in records),'independent_runtime':'NumPy vs PyTorch (separate implementations)','pretrained_provenance_verified':False,'license_verified':False,'reference_transformers_parity_verified':False,'warning':'This report alone cannot establish provenance or license.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--model-dir',required=True);p.add_argument('--prompt',action='append',required=True);p.add_argument('--output',required=True);p.add_argument('--atol',type=float,default=1e-4);args=p.parse_args()
 result=compare(args.model_dir,args.prompt,args.atol)
 Path(args.output).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps({'all_passed':result['all_passed'],'records':result['records']},ensure_ascii=False))
 if not result['all_passed']:raise SystemExit(1)
if __name__=='__main__':main()
