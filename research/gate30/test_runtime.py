import json,tempfile,unittest
from pathlib import Path
import numpy as np
from safetensors.numpy import save_file
from gpt2_tokenizer import byte_encoder
from runtime import Runtime,manifest
class Test(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
  rng=np.random.default_rng(42);d=8
  self.cfg={'model_type':'gpt2','activation_function':'gelu_new','n_embd':d,'n_head':2,'n_layer':1,'n_positions':24,'vocab_size':256,'layer_norm_epsilon':1e-5}
  w={}
  def put(k,shape,ones=False):w[k]=np.ones(shape,dtype=np.float32) if ones else rng.normal(0,.01,shape).astype(np.float32)
  put('transformer.wte.weight',(256,d));put('transformer.wpe.weight',(24,d))
  p='transformer.h.0.'
  for n in ('ln_1','ln_2'):
   put(p+n+'.weight',(d,),True);put(p+n+'.bias',(d,))
  for n,shape in [('attn.c_attn',(d,3*d)),('attn.c_proj',(d,d)),('mlp.c_fc',(d,4*d)),('mlp.c_proj',(4*d,d))]:
   put(p+n+'.weight',shape);put(p+n+'.bias',(shape[1],))
  put('transformer.ln_f.weight',(d,),True);put('transformer.ln_f.bias',(d,))
  save_file(w,str(self.p/'model.safetensors'))
  (self.p/'config.json').write_text(json.dumps(self.cfg))
  (self.p/'vocab.json').write_text(json.dumps({c:i for i,c in enumerate(byte_encoder().values())}))
  (self.p/'merges.txt').write_text('#version: 0.2\n')
 def test_encode_unicode(self):self.assertEqual(Runtime(self.p).tokenizer.decode(Runtime(self.p).encode('Привет 🚀')),'Привет 🚀')
 def test_logits_shape(self):self.assertEqual(Runtime(self.p).logits('hi').shape,(1,2,256))
 def test_generate(self):
  r=Runtime(self.p).generate('Hi',3);self.assertEqual(len(r['new_token_ids']),3)
 def test_zero_generation(self):self.assertEqual(Runtime(self.p).generate('Hi',0)['output_text'],'Hi')
 def test_deterministic(self):self.assertEqual(Runtime(self.p).generate('Hi',3)['output_ids'],Runtime(self.p).generate('Hi',3)['output_ids'])
 def test_manifest(self):self.assertEqual(len(manifest(self.p)),4);Runtime(self.p,manifest(self.p))
 def test_tamper(self):
  m=manifest(self.p);(self.p/'merges.txt').write_text('tampered')
  with self.assertRaises(ValueError):Runtime(self.p,m)
 def test_missing_manifest_entry(self):
  m=manifest(self.p);m.pop('merges.txt')
  with self.assertRaises(ValueError):Runtime(self.p,m)
 def test_empty(self):
  with self.assertRaises(ValueError):Runtime(self.p).logits('')
 def test_budget(self):
  with self.assertRaises(ValueError):Runtime(self.p).generate('Hi',-1)
 def test_context_limit(self):
  self.assertEqual(len(Runtime(self.p).generate('Hello',100)['output_ids']),24)
 def test_wrong_vocab(self):
  self.cfg['vocab_size']=257;(self.p/'config.json').write_text(json.dumps(self.cfg))
  with self.assertRaises(ValueError):Runtime(self.p)
if __name__=='__main__':unittest.main()
