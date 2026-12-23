"""Offline GPT-2 byte-level BPE tokenizer for vocab.json and merges.txt.
No pretrained tokenizer downloaded. Requires the third-party 'regex' package.
"""
import json
from functools import lru_cache
from pathlib import Path
import regex
PATTERN=regex.compile(r"'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+")
def byte_encoder():
 bs=list(range(ord('!'),ord('~')+1))+list(range(ord('¡'),ord('¬')+1))+list(range(ord('®'),ord('ÿ')+1))
 cs=bs[:];n=0
 for b in range(256):
  if b not in bs:bs.append(b);cs.append(256+n);n+=1
 return dict(zip(bs,map(chr,cs)))
class GPT2Tokenizer:
 def __init__(self,vocab,merges):
  if not isinstance(vocab,dict) or not vocab or len(set(vocab.values()))!=len(vocab):raise ValueError('invalid vocabulary')
  if any(not isinstance(k,str) or type(v) is not int or v<0 for k,v in vocab.items()):raise ValueError('invalid token IDs')
  self.vocab=vocab;self.inverse={v:k for k,v in vocab.items()};self.ranks={tuple(pair):i for i,pair in enumerate(merges)}
  self.byte_to_char=byte_encoder();self.char_to_byte={v:k for k,v in self.byte_to_char.items()}
 @classmethod
 def from_directory(cls,directory):
  root=Path(directory);vocab=json.loads((root/'vocab.json').read_text(encoding='utf-8'))
  merges=[]
  for line in (root/'merges.txt').read_text(encoding='utf-8').splitlines():
   if not line.strip() or line.startswith('#'):continue
   pair=line.split()
   if len(pair)!=2:raise ValueError('invalid merge pair')
   merges.append(pair)
  return cls(vocab,merges)
 @lru_cache(maxsize=16384)
 def bpe(self,token):
  word=tuple(token)
  while len(word)>1:
   options=[(self.ranks[(word[i],word[i+1])],i) for i in range(len(word)-1) if (word[i],word[i+1]) in self.ranks]
   if not options:break
   _,idx=min(options);word=word[:idx]+(word[idx]+word[idx+1],)+word[idx+2:]
  return word
 def encode(self,text):
  if not isinstance(text,str):raise TypeError('text must be str')
  ids=[]
  for token in PATTERN.findall(text):
   mapped=''.join(self.byte_to_char[b] for b in token.encode('utf-8'))
   for subtoken in self.bpe(mapped):
    if subtoken not in self.vocab:raise ValueError('vocabulary missing token '+repr(subtoken))
    ids.append(self.vocab[subtoken])
  return ids
 def decode(self,ids):
  chars=''.join(self.inverse[int(i)] for i in ids)
  return bytes(self.char_to_byte[c] for c in chars).decode('utf-8',errors='replace')
