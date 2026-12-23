import unittest
from retrieval import FactStore,Record
from experiment import make,evaluate
class TestGate15(unittest.TestCase):
    def setUp(self):self.r=Record('x','What is the color of box 123?','blue','train');self.s=FactStore([self.r])
    def test_exact(self):self.assertEqual(self.s.query(self.r.question)['answer'],'blue')
    def test_source(self):self.assertEqual(self.s.query(self.r.question)['source'],'x')
    def test_unknown(self):self.assertIsNone(self.s.query('Where is the galaxy?')['answer'])
    def test_version_stable(self):self.assertEqual(self.s.version,FactStore([self.r]).version)
    def test_append_version(self):self.assertNotEqual(self.s.version,self.s.append(Record('y','Where is box 456?','room','new')).version)
    def test_append_immutable(self):self.assertEqual(len(self.s.records),1)
    def test_duplicate(self):
        with self.assertRaises(ValueError):FactStore([self.r,self.r])
    def test_empty(self):
        with self.assertRaises(ValueError):FactStore([Record('','','','')])
    def test_ambiguity(self):
        s=FactStore([self.r,Record('y',self.r.question,'red','train')]);self.assertIsNone(s.query(self.r.question)['answer'])
    def test_determinism(self):self.assertEqual(make(),make())
    def test_partition(self):
        r=make();self.assertEqual(len({x.key for x in r}),len(r))
    def test_evaluation(self):
        x=evaluate();self.assertEqual(x['heldout_answer_accuracy_before'],0);self.assertEqual(x['heldout_answer_accuracy_after'],1)
if __name__=='__main__':unittest.main()
