"""Neural Data Storage prototype: immutable blobs and atomic manifest; single writer only."""
import hashlib,json,os,tempfile
from pathlib import Path
def sha256(data):return hashlib.sha256(data).hexdigest()
def sync_dir(path):
 fd=os.open(path,os.O_RDONLY|getattr(os,'O_DIRECTORY',0))
 try:os.fsync(fd)
 finally:os.close(fd)
class NDS:
 def __init__(self,root):
  self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True)
  self.blobs=self.root/'blobs';self.blobs.mkdir(exist_ok=True)
  self.manifest_path=self.root/'manifest.json'
  if not self.manifest_path.exists():self._atomic_write(self.manifest_path,self._encode({'version':1,'generation':0,'objects':{}}))
  self.verify_manifest()
 @staticmethod
 def _encode(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
 @staticmethod
 def _valid_key(key):
  if not isinstance(key,str) or not key or len(key)>200 or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-' for c in key):raise ValueError('invalid object key')
 def _atomic_write(self,destination,data):
  fd,tmp=tempfile.mkstemp(prefix='.pending-',dir=self.root)
  try:
   with os.fdopen(fd,'wb') as out:out.write(data);out.flush();os.fsync(out.fileno())
   os.replace(tmp,destination);sync_dir(self.root)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 def verify_manifest(self):
  raw=self.manifest_path.read_bytes()
  if len(raw)>8_000_000:raise ValueError('manifest too large')
  obj=json.loads(raw)
  if set(obj)!={'version','generation','objects'} or obj['version']!=1 or type(obj['generation']) is not int or obj['generation']<0 or not isinstance(obj['objects'],dict):raise ValueError('invalid manifest')
  for key,digest in obj['objects'].items():
   self._valid_key(key)
   if not isinstance(digest,str) or len(digest)!=64 or any(c not in '0123456789abcdef' for c in digest):raise ValueError('invalid digest')
  return obj
 def commit(self,updates,expected_generation=None):
  if not isinstance(updates,dict) or not updates:raise ValueError('nonempty updates required')
  current=self.verify_manifest()
  if expected_generation is not None and current['generation']!=expected_generation:raise RuntimeError('stale generation')
  staged={}
  for key,data in updates.items():
   self._valid_key(key)
   if not isinstance(data,bytes):raise TypeError('blob must be bytes')
   digest=sha256(data);target=self.blobs/digest
   if not target.exists():
    fd,tmp=tempfile.mkstemp(prefix='.blob-',dir=self.blobs)
    try:
     with os.fdopen(fd,'wb') as out:out.write(data);out.flush();os.fsync(out.fileno())
     if not target.exists():os.replace(tmp,target)
     sync_dir(self.blobs)
    finally:
     if os.path.exists(tmp):os.unlink(tmp)
   elif sha256(target.read_bytes())!=digest:raise ValueError('existing blob corrupted')
   staged[key]=digest
  new={'version':1,'generation':current['generation']+1,'objects':{**current['objects'],**staged}}
  self._atomic_write(self.manifest_path,self._encode(new))
  return new['generation']
 def read(self,key):
  self._valid_key(key);digest=self.verify_manifest()['objects'][key]
  data=(self.blobs/digest).read_bytes()
  if sha256(data)!=digest:raise ValueError('blob checksum mismatch')
  return data
 def audit(self):
  m=self.verify_manifest()
  for key in m['objects']:self.read(key)
  return {'generation':m['generation'],'objects':len(m['objects']),'all_verified':True}
