"""Synthetic evidence availability benchmark. No neural model is used."""
import json,random,re,time
from dataclasses import dataclass
@dataclass(frozen=True)
class Fact:
 id:int
 device:str
 value:str
 document:str
def dataset(n=240,seed=16):
 rng=random.Random(seed);ids=rng.sample(range(10000,99999),n);rows=[]
 for i,ident in enumerate(ids):
  device=f'DEV-{ident}';value=f'CAL-{rng.randrange(10**12):012d}'
  rows.append(Fact(i,device,value,f'Calibration register for {device}: {value}.'))
 return rows
def question(f,paraphrase=False):
 return (f'Find the calibration identifier assigned to {f.device}.' if paraphrase else f'What is the calibration code of {f.device}?')
def retrieve(q,docs):
 found=re.findall(r'\bDEV-\d{5}\b',q)
 if len(found)!=1:return None
 matches=[d for d in docs if d.device==found[0]]
 return matches[0] if len(matches)==1 else None
def answer(context):
 if context is None:return None
 m=re.search(r'\bCAL-\d{12}\b',context)
 return m.group(0) if m else None
def evaluate(n=240,seed=16):
 rows=dataset(n,seed);known=rows[:n//2];held=rows[n//2:];scenarios={}
 for name in ('closed_book','retrieved','oracle'):
  outputs=[];start=time.perf_counter()
  for f in held:
   if name=='closed_book':context=None
   elif name=='retrieved':
    doc=retrieve(question(f,True),known);context=doc.document if doc else None
   else:context=f.document
   outputs.append(answer(context))
  elapsed=time.perf_counter()-start
  scenarios[name]={'accuracy':sum(a==f.value for a,f in zip(outputs,held))/len(held),'abstention':sum(a is None for a in outputs)/len(held),'elapsed_ms':elapsed*1000}
 augmented=known+held;outputs=[]
 for f in held:
  doc=retrieve(question(f,True),augmented)
  outputs.append(answer(doc.document if doc else None))
 scenarios['retrieved_after_insertion']={'accuracy':sum(a==f.value for a,f in zip(outputs,held))/len(held),'abstention':sum(a is None for a in outputs)/len(held)}
 unknown=[f'Find the calibration identifier assigned to DEV-{90000+i}.' for i in range(50) if not any(f.device==f'DEV-{90000+i}' for f in augmented)]
 return {'scope':'synthetic exact-identifier retrieval and deterministic answer extractor; NO neural model, NO language generalization','n_total':n,'n_heldout':len(held),'scenarios':scenarios,'unknown_abstention':sum(retrieve(q,augmented) is None for q in unknown)/len(unknown),'caveats':['Oracle has answer in context by definition','No natural-language model is used','Measured CPU timing is not tokens/sec','The index is deliberately missing held-out facts before insertion']}
if __name__=='__main__':print(json.dumps(evaluate(),indent=2))
