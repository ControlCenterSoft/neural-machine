"""Paired-seed audit; descriptive only. Three seeds cannot establish general superiority."""
import json,math,statistics
from pathlib import Path
METRICS=('heldout_accuracy','heldout_loss','training_s','batch8_median_ms')
def audit(data):
    rows={}
    for r in data['records']:
        key=(r['seed'],r['mode'])
        if key in rows or r['mode'] not in ('dense','acf'):raise ValueError('duplicate/invalid model')
        if any(not isinstance(r[k],(int,float)) or not math.isfinite(r[k]) for k in METRICS):raise ValueError('invalid metric')
        rows[key]=r
    seeds=sorted({s for s,_ in rows})
    if len(seeds)<2 or set(rows)!={(s,m) for s in seeds for m in ('dense','acf')}:raise ValueError('unpaired')
    result={}
    for metric in METRICS:
        pairs=[(rows[(s,'dense')][metric],rows[(s,'acf')][metric]) for s in seeds]
        delta=[a-d for d,a in pairs]
        result[metric]={'dense_mean':statistics.mean(d for d,a in pairs),'acf_mean':statistics.mean(a for d,a in pairs),
          'paired_acf_minus_dense':delta,'mean_delta':statistics.mean(delta),
          'sd_delta':statistics.stdev(delta),'sem_delta':statistics.stdev(delta)/math.sqrt(len(delta)),
          'positive_delta_seeds':sum(x>0 for x in delta),'negative_delta_seeds':sum(x<0 for x in delta)}
    return {'seeds':seeds,'n_seeds':len(seeds),'statistics':result,
      'caveats':['Only three seeds','Active FLOPs and training compute unmatched','Small document corpus','Token observations correlated','CPU timings not GPU throughput']}
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--output',required=True);a=p.parse_args()
    Path(a.output).write_text(json.dumps(audit(json.loads(Path(a.input).read_text())),indent=2)+'\n')
