import unittest,sys,tempfile
from pathlib import Path
import numpy as np,torch
sys.path.insert(0,str(Path(__file__).parent))
from neural_ir_numpy import forward
from model import TinyGPT,export_nmb
class Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  torch.manual_seed(2026);cls.model=TinyGPT().eval();cls.weights={k:v.detach().numpy().copy() for k,v in cls.model.state_dict().items()};cls.cfg=cls.model.config
 def parity(self,b,t):
  torch.manual_seed(b*100+t);tokens=torch.randint(0,self.cfg['vocab'],(b,t))
  with torch.no_grad():ref=self.model(tokens).numpy()
  out=forward(tokens.numpy(),self.weights,self.cfg)
  self.assertLess(float(np.max(np.abs(out-ref))),2e-4)
  self.assertTrue(np.array_equal(out.argmax(-1),ref.argmax(-1)))
 def test_single(self):self.parity(1,1)
 def test_batch(self):self.parity(3,7)
 def test_long(self):self.parity(2,32)
 def test_short(self):self.parity(4,2)
 def test_causal(self):
  t=np.array([[1,2,3,4]]);s=t.copy();s[0,-1]=5
  a=forward(t,self.weights,self.cfg);b=forward(s,self.weights,self.cfg)
  self.assertLess(float(np.max(np.abs(a[:,:-1]-b[:,:-1]))),1e-5)
 def test_bad_shape(self):
  with self.assertRaises(ValueError):forward(np.array([1,2]),self.weights,self.cfg)
 def test_bad_token(self):
  with self.assertRaises(ValueError):forward(np.array([[999]]),self.weights,self.cfg)
 def test_export_import_weights(self):
  with tempfile.TemporaryDirectory() as d:
   export_nmb(self.model,d)
   with np.load(Path(d)/'weights.npz',allow_pickle=False) as archive:weights={k:archive[k] for k in archive.files}
   t=np.array([[1,2,3]])
   with torch.no_grad():ref=self.model(torch.tensor(t)).numpy()
   self.assertLess(float(np.max(np.abs(forward(t,weights,self.cfg)-ref))),2e-4)
if __name__=='__main__':unittest.main()
