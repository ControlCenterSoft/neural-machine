"""Gate31: explicit NDS snapshots, restore, verification and fault injection.

Extends Gate12 single-writer host-filesystem prototype. No native filesystem.
"""
import json,os
from pathlib import Path
from nds import NDS,sha256,sync_dir

class SnapshotNDS(NDS):
 def __init__(self,root):
  super().__init__(root)
  self.snapshots=self.root/'snapshots'
  self.snapshots.mkdir(exist_ok=True)
  sync_dir(self.root)
 @staticmethod
 def valid_snapshot(name):
  NDS._valid_key(name)
  if name.startswith('.'):raise ValueError('reserved snapshot name')
 def snapshot(self,name,failpoint=None):
  self.valid_snapshot(name)
  target=self.snapshots/(name+'.json')
  if target.exists():raise FileExistsError(name)
  state=self.verify_manifest()
  self._verify_objects(state)
  if failpoint=='before_write':raise RuntimeError('injected before_write')
  self._atomic_snapshot(target,self._encode(state))
  return {'name':name,'generation':state['generation'],'objects':len(state['objects'])}
 def _atomic_snapshot(self,target,data):
  import tempfile
  fd,tmp=tempfile.mkstemp(prefix='.pending-',dir=self.snapshots)
  try:
   with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
   if target.exists():raise FileExistsError(target)
   os.replace(tmp,target);sync_dir(self.snapshots)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 def read_snapshot(self,name):
  self.valid_snapshot(name)
  path=self.snapshots/(name+'.json')
  if path.is_symlink():raise ValueError('snapshot symlink')
  raw=path.read_bytes()
  if len(raw)>8_000_000:raise ValueError('oversized snapshot')
  state=json.loads(raw)
  if set(state)!={'version','generation','objects'} or state['version']!=1 or type(state['generation']) is not int or state['generation']<0 or not isinstance(state['objects'],dict):raise ValueError('invalid snapshot')
  for key,digest in state['objects'].items():
   self._valid_key(key)
   if not isinstance(digest,str) or len(digest)!=64 or any(c not in '0123456789abcdef' for c in digest):raise ValueError('invalid snapshot digest')
  return state
 def _verify_objects(self,state):
  for digest in set(state['objects'].values()):
   path=self.blobs/digest
   if path.is_symlink():raise ValueError('blob symlink')
   if sha256(path.read_bytes())!=digest:raise ValueError('corrupted blob')
 def restore(self,name,expected_generation=None,failpoint=None):
  state=self.read_snapshot(name)
  self._verify_objects(state)
  current=self.verify_manifest()
  if expected_generation is not None and current['generation']!=expected_generation:raise RuntimeError('stale generation')
  if failpoint=='before_publish':raise RuntimeError('injected before_publish')
  new={'version':1,'generation':current['generation']+1,'objects':dict(state['objects'])}
  self._atomic_write(self.manifest_path,self._encode(new))
  return new['generation']
 def read_at(self,name,key):
  self._valid_key(key)
  state=self.read_snapshot(name);digest=state['objects'][key]
  path=self.blobs/digest
  if path.is_symlink():raise ValueError('blob symlink')
  data=path.read_bytes()
  if sha256(data)!=digest:raise ValueError('blob checksum mismatch')
  return data
 def audit_snapshots(self):
  names=sorted(p.stem for p in self.snapshots.glob('*.json'))
  for name in names:self._verify_objects(self.read_snapshot(name))
  return {'snapshots':len(names),'verified':True,'names':names}
