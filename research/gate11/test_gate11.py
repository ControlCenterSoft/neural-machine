"""Gate11 tests; run with PYTHONPATH=research/gate10:research/gate09:research/gate11."""
import unittest,tempfile,json
from pathlib import Path
import numpy as np,torch
from gate09 import train
from ir import lower_tiny
from portable import save_graph,load_graph
class Gate11(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.m,cls.x,_=train(30)
  cls.w={k:v.detach().numpy().copy() for k,v in cls.m.state_dict().items()}
 def graph(self):return lower_tiny(self.w,self.m.config,2,7)
 def test_roundtrip(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";g=self.graph();save_graph(g,p);h=load_graph(p)
   ids=self.x[:2,:7].numpy();pos=np.broadcast_to(np.arange(7,dtype=np.int64),(2,7)).copy()
   self.assertTrue(np.array_equal(g.run({"ids":ids,"position_ids":pos}),h.run({"ids":ids,"position_ids":pos})))
 def test_pytorch_parity(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p)
   ids=self.x[:2,:7];pos=np.broadcast_to(np.arange(7,dtype=np.int64),(2,7)).copy()
   with torch.no_grad():ref=self.m(ids).numpy()
   self.assertLess(float(np.max(np.abs(load_graph(p).run({"ids":ids.numpy(),"position_ids":pos})-ref))),1e-4)
 def test_corruption(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p);f=next(p.glob("w*.npy"));f.write_bytes(f.read_bytes()+b"x")
   with self.assertRaises(ValueError):load_graph(p)
 def test_bad_version(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p);f=p/"graph.json";m=json.loads(f.read_text());m["version"]=99;f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):load_graph(p)
 def test_missing_dependency(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p);f=p/"graph.json";m=json.loads(f.read_text());m["ops"][0]["inputs"]=["missing"];f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):load_graph(p)
 def test_path_traversal(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p);f=p/"graph.json";m=json.loads(f.read_text());k=next(iter(m["weights"]));m["weights"][k]["file"]="../../secret.npy";f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):load_graph(p)
 def test_no_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"model";save_graph(self.graph(),p)
   with self.assertRaises(FileExistsError):save_graph(self.graph(),p)
 def test_deterministic(self):
  with tempfile.TemporaryDirectory() as d:
   self.assertEqual(save_graph(self.graph(),Path(d)/"a"),save_graph(self.graph(),Path(d)/"b"))
if __name__=="__main__":unittest.main()
