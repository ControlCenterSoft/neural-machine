import json,tempfile,unittest
from pathlib import Path
from bridge import sha256_file,inventory,check_local_model
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
 def valid(self):
  (self.p/'config.json').write_text(json.dumps({'model_type':'gpt2'}));(self.p/'tokenizer.json').write_text('{}');(self.p/'model.safetensors').write_bytes(b'fake');return self.p
 def test_hash(self):
  p=self.p/'x';p.write_bytes(b'abc');self.assertEqual(sha256_file(p),'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
 def test_inventory(self):self.assertEqual(len(inventory(self.valid())),3)
 def test_valid(self):self.assertEqual(check_local_model(self.valid())['model_type'],'gpt2')
 def test_missing_config(self):
  with self.assertRaises(ValueError):check_local_model(self.p)
 def test_missing_tokenizer(self):
  self.valid();(self.p/'tokenizer.json').unlink()
  with self.assertRaises(ValueError):check_local_model(self.p)
 def test_missing_weights(self):
  self.valid();(self.p/'model.safetensors').unlink()
  with self.assertRaises(ValueError):check_local_model(self.p)
 def test_pickle_reject(self):
  self.valid();(self.p/'x.bin').write_bytes(b'')
  with self.assertRaises(ValueError):check_local_model(self.p)
 def test_invalid_config(self):
  self.valid();(self.p/'config.json').write_text('{}')
  with self.assertRaises(ValueError):check_local_model(self.p)
 def test_symlink_reject(self):
  self.valid();(self.p/'link').symlink_to(self.p/'config.json')
  with self.assertRaises(ValueError):inventory(self.p)
 def test_inventory_deterministic(self):self.assertEqual(inventory(self.valid()),inventory(self.p))
if __name__=='__main__':unittest.main()
