import unittest
from gate16 import dataset,question,retrieve,answer,evaluate
class TestGate16(unittest.TestCase):
 def setUp(self):self.rows=dataset(20)
 def test_determinism(self):self.assertEqual(self.rows,dataset(20))
 def test_unique(self):self.assertEqual(len({f.device for f in self.rows}),20)
 def test_ground_truth(self):self.assertTrue(all(f.value in f.document for f in self.rows))
 def test_paraphrase(self):self.assertIn(self.rows[0].device,question(self.rows[0],True))
 def test_retrieve(self):self.assertEqual(retrieve(question(self.rows[0],True),self.rows),self.rows[0])
 def test_unknown(self):self.assertIsNone(retrieve('Find calibration for DEV-99999.',self.rows))
 def test_ambiguous(self):self.assertIsNone(retrieve(question(self.rows[0]),self.rows+[self.rows[0]]))
 def test_no_identifier(self):self.assertIsNone(retrieve('What is the calibration code?',self.rows))
 def test_extract(self):self.assertEqual(answer(self.rows[0].document),self.rows[0].value)
 def test_abstain(self):self.assertIsNone(answer(None))
 def test_bad_context(self):self.assertIsNone(answer('Calibration unknown.'))
 def test_eval(self):
  r=evaluate(40);s=r['scenarios']
  self.assertEqual(s['closed_book']['accuracy'],0)
  self.assertEqual(s['retrieved']['accuracy'],0)
  self.assertEqual(s['oracle']['accuracy'],1)
  self.assertEqual(s['retrieved_after_insertion']['accuracy'],1)
 def test_unknown_abstention(self):self.assertEqual(evaluate(40)['unknown_abstention'],1)
 def test_heldout(self):self.assertEqual(evaluate(40)['n_heldout'],20)
if __name__=='__main__':unittest.main()
