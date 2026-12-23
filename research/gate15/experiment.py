"""Controlled retrieval benchmark; held-out facts, not held-out linguistic paraphrases."""
import json
import random
from retrieval import FactStore,Record

TEMPLATES = [
    'What is the calibration code for device {i}?',
    'What is the maintenance token for device {i}?',
    'What is the inspection label for device {i}?',
]

def make(seed=2026,n=300):
    rng=random.Random(seed)
    ids=list(range(n));rng.shuffle(ids)
    records=[]
    for i in ids:
        t=TEMPLATES[i%3].format(i=i)
        a=f'R{rng.randrange(10**12):012d}'
        records.append(Record(f'device-{i}',t,a,'train' if i<150 else 'unseen'))
    return records

def evaluate():
    records=make()
    known=records[:150];unseen=records[150:]
    assert not {r.key for r in known}&{r.key for r in unseen}
    store=FactStore(known)
    before=[store.query(r.question) for r in unseen]
    for r in unseen:store=store.append(r)
    after=[store.query(r.question) for r in unseen]
    negative=[store.query(f'What is the calibration code for device {i}?') for i in range(500,550)]
    def accuracy(rows,preds):return sum(p['answer']==r.answer for r,p in zip(rows,preds))/len(rows)
    return {'scope':'exact lexical retrieval, synthetic device codes; not LLM or paraphrase generalization',
            'records_initial':len(known),'records_added':len(unseen),
            'heldout_answer_accuracy_before':accuracy(unseen,before),
            'heldout_answer_accuracy_after':accuracy(unseen,after),
            'unseen_abstention_before':sum(p['answer'] is None for p in before)/len(before),
            'negative_abstention_after':sum(p['answer'] is None for p in negative)/len(negative),
            'model_weight_updates':0,'memory_version':store.version}
if __name__=='__main__':print(json.dumps(evaluate(),indent=2))
