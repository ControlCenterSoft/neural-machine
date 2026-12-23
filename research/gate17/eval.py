"""Gate17: model-agnostic retrieval evaluation. No pretrained model bundled."""
import json,re,statistics,time
from dataclasses import dataclass
from pathlib import Path
@dataclass(frozen=True)
class Example:
 id:str
 question:str
 answer:str
 source_id:str
 source_text:str
 distractor_text:str
def load_examples(path):
 obj=json.loads(Path(path).read_text(encoding='utf-8'))
 if not isinstance(obj,list) or not obj:raise ValueError('nonempty list')
 out=[]
 for r in obj:
  if set(r)!={'id','question','answer','source_id','source_text','distractor_text'}:raise ValueError('fields')
  if not all(isinstance(v,str) and v.strip() for v in r.values()):raise ValueError('empty field')
  out.append(Example(**r))
 if len({e.id for e in out})!=len(out):raise ValueError('duplicate ids')
 return out
def normalize(text):return ' '.join(re.findall(r'\w+',text.casefold()))
def exact_match(prediction,answer):return normalize(prediction)==normalize(answer)
class FrozenModel:
 def predict(self,question,context):raise NotImplementedError
class AbstainingExtractor(FrozenModel):
 """Smoke-test adapter only, NOT an LLM."""
 def predict(self,question,context):
  if context is None:return 'ABSTAIN'
  m=re.search(r'Answer:\s*([^\n]+)',context)
  return m.group(1).strip() if m else 'ABSTAIN'
def evaluate(model,examples,mode,retriever=None):
 if mode not in ('closed','retrieved','oracle','distractor'):raise ValueError('mode')
 rows=[]
 for e in examples:
  if mode=='closed':ctx=None;source=None
  elif mode=='oracle':ctx=e.source_text;source=e.source_id
  elif mode=='distractor':ctx=e.distractor_text;source='distractor'
  else:
   if retriever is None:raise ValueError('retriever required')
   result=retriever(e.question)
   source,ctx=result if result is not None else (None,None)
  start=time.perf_counter();prediction=model.predict(e.question,ctx);elapsed=time.perf_counter()-start
  rows.append({'id':e.id,'prediction':prediction,'answer':e.answer,'exact_match':exact_match(prediction,e.answer),'abstained':normalize(prediction)=='abstain','source_id':source,'source_correct':source==e.source_id,'latency_ms':elapsed*1000})
 return {'mode':mode,'n':len(rows),'exact_match':statistics.mean(r['exact_match'] for r in rows),'abstention_rate':statistics.mean(r['abstained'] for r in rows),'source_accuracy':statistics.mean(r['source_correct'] for r in rows),'median_model_call_ms':statistics.median(r['latency_ms'] for r in rows),'records':rows}
def lexical_retriever(examples):
 docs=[(e.source_id,e.source_text) for e in examples]+[('distractor-'+e.id,e.distractor_text) for e in examples]
 def retrieve(question):
  terms=set(normalize(question).split())
  ranked=sorted([(len(terms&set(normalize(doc).split())),id,doc) for id,doc in docs],key=lambda t:(-t[0],t[1]))
  return (ranked[0][1],ranked[0][2]) if ranked and ranked[0][0]>0 else None
 return retrieve
def run(model,examples):
 retriever=lexical_retriever(examples)
 return {'disclaimer':'Adapter supplied by caller; AbstainingExtractor is NOT a pretrained model','results':[evaluate(model,examples,m,retriever) for m in ('closed','retrieved','oracle','distractor')]}
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--data',default='fixture.json');p.add_argument('--out',default='results.json');a=p.parse_args()
 result=run(AbstainingExtractor(),load_examples(a.data));Path(a.out).write_text(json.dumps(result,indent=2),encoding='utf-8')
 print(json.dumps({r['mode']:r['exact_match'] for r in result['results']},indent=2))
