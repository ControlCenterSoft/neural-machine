"""Gate30: offline GPT-2 text->token IDs->NumPy logits->greedy text.
Local checkpoint only. Provenance/license are NOT established by this module.
"""
import hashlib,json
from pathlib import Path
import numpy as np
from gpt2_numpy import load_model,forward
from gpt2_tokenizer import GPT2Tokenizer

def sha256(path):
 h=hashlib.sha256()
 with Path(path).open('rb') as f:
  for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
 return h.hexdigest()

class Runtime:
 def __init__(self,root,expected=None):
  root=Path(root).resolve(strict=True)
  if not root.is_dir():raise ValueError('not directory')
  required=['config.json','model.safetensors','vocab.json','merges.txt']
  if expected is not None:
   if set(expected)!=set(required):raise ValueError('manifest must cover all inputs')
   for name in required:
    p=root/name
    if p.is_symlink() or not p.is_file() or sha256(p)!=expected[name]:
     raise ValueError('checkpoint integrity failure: '+name)
  self.config,self.weights=load_model(root)
  self.tokenizer=GPT2Tokenizer.from_directory(root)
  if len(self.tokenizer.vocab)!=int(self.config['vocab_size']):raise ValueError('vocab size mismatch')
  if set(self.tokenizer.vocab.values())!=set(range(int(self.config['vocab_size']))):
   raise ValueError('non-contiguous token IDs')
  self.root=root
 def encode(self,text):return self.tokenizer.encode(text)
 def logits(self,text):
  ids=self.encode(text)
  if not ids:raise ValueError('empty prompt')
  return forward(self.weights,self.config,np.array([ids],dtype=np.int64))
 def generate(self,prompt,max_new_tokens=8):
  if not isinstance(max_new_tokens,int) or max_new_tokens<0:raise ValueError('token budget')
  ids=self.encode(prompt)
  if not ids:raise ValueError('empty prompt')
  prefix=len(ids)
  for _ in range(max_new_tokens):
   if len(ids)>=int(self.config['n_positions']):break
   z=forward(self.weights,self.config,np.array([ids],dtype=np.int64))
   ids.append(int(np.argmax(z[0,-1])))
  return {'input_ids':ids[:prefix],'new_token_ids':ids[prefix:],
          'output_ids':ids,'output_text':self.tokenizer.decode(ids),
          'checkpoint_sha256':sha256(self.root/'model.safetensors')}

def manifest(root):
 root=Path(root)
 return {name:sha256(root/name) for name in ('config.json','model.safetensors','vocab.json','merges.txt')}
