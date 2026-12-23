"""Publish and restore a portable Neural IR graph via transactional NDS."""
import tempfile,time
from pathlib import Path
from nds import NDS
from portable import save_graph,load_graph
PREFIX='model.'
def publish(graph,store,expected_generation=None):
 with tempfile.TemporaryDirectory() as tmp:
  folder=Path(tmp)/'export';save_graph(graph,folder)
  updates={PREFIX+p.name:p.read_bytes() for p in folder.iterdir() if p.is_file()}
  if 'model.graph.json' not in updates:raise ValueError('missing graph')
  return store.commit(updates,expected_generation=expected_generation)
def restore(store):
 snapshot=store.verify_manifest()
 keys=[k for k in snapshot['objects'] if k.startswith(PREFIX)]
 if 'model.graph.json' not in keys:raise KeyError('model.graph.json')
 with tempfile.TemporaryDirectory() as tmp:
  folder=Path(tmp)/'model';folder.mkdir()
  for key in keys:
   name=key[len(PREFIX):]
   if not name or '/' in name or '\\' in name or name.startswith('.') or name!='graph.json' and not (name.startswith('w') and name.endswith('.npy')):raise ValueError('invalid model key')
   (folder/name).write_bytes(store.read(key))
  return load_graph(folder)
def timed_restore(store,rounds=3):
 if rounds<=0:raise ValueError('rounds')
 samples=[]
 for _ in range(rounds):
  start=time.perf_counter();restore(store);samples.append((time.perf_counter()-start)*1000)
 return {'restore_ms':samples,'mean_ms':sum(samples)/len(samples),'note':'Local CPU filesystem timings, not cold physical NVMe or GPU transfers'}
