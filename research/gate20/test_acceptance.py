import json,tempfile,unittest
from pathlib import Path
from acceptance import inspect_evidence,sha
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);self.p=Path(self.t.name)
  (self.p/'w.safetensors').write_bytes(b'synthetic')
  self.d=dict(model_id='test',revision='rev',license_id='MIT',license_url='https://example.test/license',source_url='https://example.test/model',weights={'w.safetensors':sha(self.p/'w.safetensors')},tokenizer_sha256='a'*64,reference_logits_sha256='b'*64,independent_logits_sha256='c'*64,max_abs_logit_error=0.,max_allowed_error=1e-4,tokenizer_parity=True,generation_parity=True,independent_runtime='numpy',real_pretrained_weights=True)
 def check(self):
  f=self.p/'evidence.json';f.write_text(json.dumps(self.d));return inspect_evidence(self.p,f)
 def test_fail_closed(self):self.assertFalse(self.check()['accepted'])
 def test_automated(self):self.assertTrue(self.check()['automated_checks_passed'])
 def test_wrong_hash(self):
  self.d['weights']['w.safetensors']='0'*64;self.assertFalse(self.check()['automated_checks_passed'])
 def test_missing(self):
  (self.p/'w.safetensors').unlink();self.assertFalse(self.check()['automated_checks_passed'])
 def test_symlink(self):
  f=self.p/'w.safetensors';f.rename(self.p/'real');f.symlink_to(self.p/'real');self.assertFalse(self.check()['automated_checks_passed'])
 def test_traversal(self):
  self.d['weights']={'../bad.safetensors':'0'*64};self.assertFalse(self.check()['automated_checks_passed'])
 def test_tokenizer(self):
  self.d['tokenizer_parity']=False;self.assertFalse(self.check()['automated_checks_passed'])
 def test_generation(self):
  self.d['generation_parity']=False;self.assertFalse(self.check()['automated_checks_passed'])
 def test_not_pretrained(self):
  self.d['real_pretrained_weights']=False;self.assertFalse(self.check()['automated_checks_passed'])
 def test_bad_tolerance(self):
  self.d['max_abs_logit_error']=1.;self.assertFalse(self.check()['automated_checks_passed'])
 def test_nan(self):
  self.d['max_abs_logit_error']=float('nan');self.assertFalse(self.check()['automated_checks_passed'])
 def test_extra_field(self):
  self.d['extra']=1
  with self.assertRaises(ValueError):self.check()
 def test_no_weights(self):
  self.d['weights']={};self.assertFalse(self.check()['automated_checks_passed'])
if __name__=='__main__':unittest.main()
