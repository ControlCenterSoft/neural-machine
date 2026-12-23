import json,tempfile,unittest
from pathlib import Path
import numpy as np
from safetensors.numpy import save_file
from preflight import inspect
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);self.p=Path(self.t.name)
  (self.p/'config.json').write_text(json.dumps({'model_type':'gpt2'}))
  (self.p/'tokenizer.json').write_text('{}')
  save_file({'w':np.arange(12,dtype=np.float32).reshape(3,4)},str(self.p/'model.safetensors'))
 def test_valid(self):self.assertEqual(inspect(self.p)['tensor_count'],1)
 def test_shape(self):self.assertEqual(inspect(self.p)['tensors']['w']['shape'],[3,4])
 def test_no_provenance(self):self.assertFalse(inspect(self.p)['pretrained_provenance_verified'])
 def test_no_parity(self):self.assertFalse(inspect(self.p)['independent_neural_ir_parity_verified'])
 def test_corrupt(self):
  (self.p/'model.safetensors').write_bytes(b'fake')
  with self.assertRaises(Exception):inspect(self.p)
 def test_missing_tokenizer(self):
  (self.p/'tokenizer.json').unlink()
  with self.assertRaises(ValueError):inspect(self.p)
 def test_pickle(self):
  (self.p/'weights.pkl').write_bytes(b'x')
  with self.assertRaises(ValueError):inspect(self.p)
 def test_python(self):
  (self.p/'modeling.py').write_text('pass')
  with self.assertRaises(ValueError):inspect(self.p)
 def test_symlink(self):
  (self.p/'alias').symlink_to(self.p/'config.json')
  with self.assertRaises(ValueError):inspect(self.p)
 def test_checksum(self):
  r=inspect(self.p);sha={s['file']:s['sha256'] for s in r['shards']}
  self.assertEqual(inspect(self.p,sha)['tensor_count'],1)
  with self.assertRaises(ValueError):inspect(self.p,{'model.safetensors':'0'*64})
 def test_bad_path(self):
  (self.p/'model.safetensors.index.json').write_text(json.dumps({'weight_map':{'w':'../escape.safetensors'}}))
  with self.assertRaises(ValueError):inspect(self.p)
 def test_index_mismatch(self):
  (self.p/'model.safetensors.index.json').write_text(json.dumps({'weight_map':{'wrong':'model.safetensors'}}))
  with self.assertRaises(ValueError):inspect(self.p)
 def test_valid_index(self):
  (self.p/'model.safetensors.index.json').write_text(json.dumps({'weight_map':{'w':'model.safetensors'}}))
  self.assertEqual(inspect(self.p)['tensor_count'],1)
 def test_no_weights(self):
  (self.p/'model.safetensors').unlink()
  with self.assertRaises(ValueError):inspect(self.p)
if __name__=='__main__':unittest.main()
