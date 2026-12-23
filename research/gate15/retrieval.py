"""Gate15: deterministic external-memory fact retrieval with abstention and audit.
No neural model, no semantic generalization, no GPU acceleration.
"""
import hashlib
import json
import re
from dataclasses import dataclass

TOKEN = re.compile(r"[a-z0-9]+")

def tokens(s):
    return set(TOKEN.findall(s.lower()))

@dataclass(frozen=True)
class Record:
    key: str
    question: str
    answer: str
    partition: str

class FactStore:
    def __init__(self, records):
        self.records = tuple(records)
        if len({r.key for r in self.records}) != len(self.records):
            raise ValueError('duplicate keys')
        for r in self.records:
            if not all((r.key, r.question, r.answer, r.partition)):
                raise ValueError('empty record field')
        self.version = self._fingerprint()

    def _fingerprint(self):
        data = [vars(r) for r in sorted(self.records, key=lambda x:x.key)]
        return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=True).encode()).hexdigest()

    def query(self, question, threshold=0.8, margin=0.15):
        q = tokens(question)
        ranked = sorted(((len(q & tokens(r.question))/max(1, len(q | tokens(r.question))), r) for r in self.records), key=lambda x:(-x[0],x[1].key))
        if not ranked or ranked[0][0] < threshold or (len(ranked)>1 and ranked[0][0]-ranked[1][0]<margin):
            return {'answer':None, 'source':None, 'confidence':'abstain', 'version':self.version}
        return {'answer':ranked[0][1].answer,'source':ranked[0][1].key,'confidence':'lexical_exactish','version':self.version}

    def append(self, record):
        return FactStore((*self.records, record))
