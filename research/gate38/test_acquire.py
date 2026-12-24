import hashlib,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from acquire_gpt2 import acquire,validate_metadata
REV='a'*40
DATA={'config.json':b'{"model_type":"gpt2"}','model.safetensors':b'weights',
      'vocab.json':b'{"a":0}','merges.txt':b'#version: 0.2'}
class Api:
 def __init__(self,sha=REV,license='mit',digest=None):
  self.sha=sha;self.license=license;self.digest=digest or hashlib.sha256(DATA['model.safetensors']).hexdigest()
 def model_info(self,repo_id,revision,files_metadata):
  sib=[SimpleNamespace(rfilename=k,lfs={'sha256':self.digest} if k=='model.safetensors' else None) for k in DATA]
  return SimpleNamespace(sha=self.sha,card_data=SimpleNamespace(license=self.license),siblings=sib)
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup)
  self.root=Path(self.t.name)
 def downloader(self,**kwargs):
  name=kwargs['filename'];p=self.root/name;p.write_bytes(DATA[name]);return str(p)
 def test_valid(self):
  r=acquire('openai-community/gpt2',REV,self.root,Api(),self.downloader)
  self.assertEqual(r['status'],'downloaded_and_weight_digest_verified')
  self.assertFalse(r['independent_logit_parity_verified'])
 def test_revision_short(self):
  with self.assertRaises(ValueError):acquire('openai-community/gpt2','main',self.root,Api(),self.downloader)
 def test_wrong_repo(self):
  with self.assertRaises(ValueError):acquire('other/gpt2',REV,self.root,Api(),self.downloader)
 def test_revision_mismatch(self):
  with self.assertRaises(ValueError):acquire('openai-community/gpt2',REV,self.root,Api(sha='b'*40),self.downloader)
 def test_wrong_license(self):
  with self.assertRaises(ValueError):acquire('openai-community/gpt2',REV,self.root,Api(license='unknown'),self.downloader)
 def test_bad_upstream_sha(self):
  with self.assertRaises(ValueError):acquire('openai-community/gpt2',REV,self.root,Api(digest='b'*64),self.downloader)
 def test_missing_lfs(self):
  info=Api().model_info('',REV,True);info.siblings[1].lfs=None
  with self.assertRaises(ValueError):validate_metadata(info,REV)
 def test_missing_tokenizer(self):
  info=Api().model_info('',REV,True);info.siblings.pop()
  with self.assertRaises(ValueError):validate_metadata(info,REV)
 def test_sha_is_64_hex(self):
  self.assertEqual(len(hashlib.sha256(DATA['model.safetensors']).hexdigest()),64)
if __name__=='__main__':unittest.main()
