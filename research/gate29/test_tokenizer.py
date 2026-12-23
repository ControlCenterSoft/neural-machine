import json,tempfile,unittest
from pathlib import Path
from gpt2_tokenizer import GPT2Tokenizer,byte_encoder
class Tests(unittest.TestCase):
 def setUp(self):
  self.encoder=byte_encoder();self.vocab={c:i for i,c in enumerate(self.encoder.values())};self.tok=GPT2Tokenizer(self.vocab,[])
 def test_bytes_bijective(self):self.assertEqual(len(set(self.encoder.values())),256)
 def test_ascii_roundtrip(self):
  s='Hello, world! 123\nNew line.';self.assertEqual(self.tok.decode(self.tok.encode(s)),s)
 def test_unicode_roundtrip(self):
  s='Привет, Neural Machine! 🚀 日本語';self.assertEqual(self.tok.decode(self.tok.encode(s)),s)
 def test_whitespace(self):
  s='  a\t\nb   ';self.assertEqual(self.tok.decode(self.tok.encode(s)),s)
 def test_empty(self):self.assertEqual(self.tok.encode(''),[]);self.assertEqual(self.tok.decode([]),'')
 def test_merge(self):
  vocab=dict(self.vocab);vocab['ab']=300;t=GPT2Tokenizer(vocab,[('a','b')])
  self.assertEqual(t.encode('ab'),[300]);self.assertEqual(t.decode([300]),'ab')
 def test_merge_priority(self):
  vocab=dict(self.vocab);vocab.update({'ab':300,'bc':301});t=GPT2Tokenizer(vocab,[('b','c'),('a','b')])
  self.assertEqual(t.encode('abc'),[self.vocab['a'],301])
 def test_file_load(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'vocab.json').write_text(json.dumps(self.vocab));(p/'merges.txt').write_text('#version: 0.2\n')
   t=GPT2Tokenizer.from_directory(p);self.assertEqual(t.decode(t.encode('Hello')),'Hello')
 def test_invalid_vocab(self):
  with self.assertRaises(ValueError):GPT2Tokenizer({'a':1,'b':1},[])
 def test_missing_token(self):
  with self.assertRaises(ValueError):GPT2Tokenizer({'a':0},[]).encode('z')
 def test_nonstring(self):
  with self.assertRaises(TypeError):self.tok.encode(None)
if __name__=='__main__':unittest.main()
