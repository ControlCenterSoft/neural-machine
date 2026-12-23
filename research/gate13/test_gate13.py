import tempfile,unittest
from pathlib import Path
import numpy as np,torch
from gate09 import train
from ir import lower_tiny
from nds import NDS
from bridge import publish,restore,timed_restore
class Gate13(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.model,cls.x,_=train(15)
  cls.w={k:v.detach().numpy().copy() for k,v in cls.model.state_dict().items()}
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.store=NDS(Path(self.tmp.name)/'nds')
 def graph(self):return lower_tiny(self.w,self.model.config,2,7)
 def publish(self):return publish(self.graph(),self.store)
 def feeds(self):return {'ids':self.x[:2,:7].numpy(),'position_ids':np.broadcast_to(np.arange(7,dtype=np.int64),(2,7)).copy()}
 def test_roundtrip(self):
  self.publish();self.assertTrue(np.array_equal(self.graph().run(self.feeds()),restore(self.store).run(self.feeds())))
 def test_torch_parity(self):
  self.publish()
  with torch.no_grad():ref=self.model(self.x[:2,:7]).numpy()
  self.assertLess(float(np.max(np.abs(restore(self.store).run(self.feeds())-ref))),1e-4)
 def test_one_generation(self):self.assertEqual(self.publish(),1)
 def test_manifest_multiple(self):
  self.publish();self.assertGreater(len(self.store.verify_manifest()['objects']),20)
 def test_reopen(self):
  self.publish();self.assertEqual(restore(NDS(self.store.root)).output,'logits')
 def test_dedup(self):
  self.publish();n=len(list(self.store.blobs.iterdir()));self.publish();self.assertEqual(n,len(list(self.store.blobs.iterdir())))
 def test_stale(self):
  self.publish()
  with self.assertRaises(RuntimeError):publish(self.graph(),self.store,expected_generation=0)
 def test_corrupt(self):
  self.publish();digest=self.store.verify_manifest()['objects']['model.graph.json'];(self.store.blobs/digest).write_bytes(b'broken')
  with self.assertRaises(ValueError):restore(self.store)
 def test_missing_model(self):
  with self.assertRaises(KeyError):restore(self.store)
 def test_orphan(self):
  self.store.commit({'unrelated':b'data'})
  with self.assertRaises(KeyError):restore(self.store)
 def test_timing(self):
  self.publish();r=timed_restore(self.store,2);self.assertEqual(len(r['restore_ms']),2)
 def test_invalid_rounds(self):
  with self.assertRaises(ValueError):timed_restore(self.store,0)
if __name__=='__main__':unittest.main()
