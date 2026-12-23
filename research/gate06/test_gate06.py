import unittest,json,tempfile
from pathlib import Path
import torch
from model import TinyGPT,export_nmb,import_nmb
from experiment import make_data,run
class Tests(unittest.TestCase):
 def setUp(self):torch.manual_seed(4);self.m=TinyGPT().eval();self.x=torch.randint(0,32,(3,7))
 def test_shape(self):self.assertEqual(tuple(self.m(self.x).shape),(3,7,32))
 def test_causality(self):
  y=self.x.clone();y[:,-1]=(y[:,-1]+1)%32
  with torch.no_grad():self.assertTrue(torch.allclose(self.m(self.x)[:,:-1],self.m(y)[:,:-1],atol=1e-6))
 def test_grad(self):self.m(self.x).square().mean().backward();self.assertIsNotNone(self.m.token.weight.grad)
 def test_bad_rank(self):
  with self.assertRaises(ValueError):self.m(self.x[0])
 def test_bad_dtype(self):
  with self.assertRaises(TypeError):self.m(self.x.float())
 def test_bad_length(self):
  with self.assertRaises(ValueError):self.m(torch.ones(1,33,dtype=torch.long))
 def test_roundtrip(self):
  with tempfile.TemporaryDirectory() as p:
   export_nmb(self.m,p);other=import_nmb(p)
   with torch.no_grad():self.assertTrue(torch.equal(self.m(self.x),other(self.x)))
 def test_generate(self):
  with tempfile.TemporaryDirectory() as p:
   export_nmb(self.m,p);other=import_nmb(p)
   self.assertTrue(torch.equal(self.m.generate(self.x[:1,:3],4),other.generate(self.x[:1,:3],4)))
 def test_bad_architecture(self):
  with tempfile.TemporaryDirectory() as p:
   export_nmb(self.m,p);f=Path(p)/'manifest.json';m=json.loads(f.read_text());m['architecture']='unknown';f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):import_nmb(p)
 def test_bad_inventory(self):
  with tempfile.TemporaryDirectory() as p:
   export_nmb(self.m,p);f=Path(p)/'manifest.json';m=json.loads(f.read_text());m['tensors'].pop(next(iter(m['tensors'])));f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):import_nmb(p)
 def test_repro(self):
  a,b=make_data(4,5,7);c,d=make_data(4,5,7);self.assertTrue(torch.equal(a,c));self.assertTrue(torch.equal(b,d))
 def test_train(self):
  r=run(steps=2);self.assertTrue(r['generated_tokens_equal']);self.assertEqual(r['max_abs_logit_difference'],0.)
if __name__=='__main__':unittest.main()
