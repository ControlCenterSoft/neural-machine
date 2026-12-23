import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'gate30'))
import test_runtime
from verify import compare
class Tests(unittest.TestCase):
 setUp=test_runtime.Test.setUp
 def test_parity_english_unicode(self):
  r=compare(self.p,['Hello','Привет 🚀','日本語'],atol=1e-4)
  self.assertTrue(r['all_passed'])
  self.assertLess(max(x['max_abs_error'] for x in r['records']),1e-4)
  self.assertFalse(r['pretrained_provenance_verified'])
 def test_bad_tolerance(self):
  with self.assertRaises(ValueError):compare(self.p,['Hello'],atol=float('nan'))
 def test_unsupported_attention(self):
  import json
  c=dict(self.cfg,scale_attn_by_inverse_layer_idx=True)
  (self.p/'config.json').write_text(json.dumps(c))
  with self.assertRaises(ValueError):compare(self.p,['Hello'])
 def test_bad_prompt(self):
  with self.assertRaises(ValueError):compare(self.p,[''])
 def test_tampered_weights(self):
  (self.p/'model.safetensors').write_bytes(b'broken')
  with self.assertRaises(Exception):compare(self.p,['Hello'])
if __name__=='__main__':unittest.main()
