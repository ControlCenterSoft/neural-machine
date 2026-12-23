import unittest,copy
from audit import audit
BASE={'records':[{'seed':s,'mode':m,'heldout_accuracy':a,'heldout_loss':l,'training_s':t,'batch8_median_ms':t} for s in (1,2) for m,a,l,t in (('dense',.3,2.,1.),('acf',.2,2.2,2.))]}
class Tests(unittest.TestCase):
 def test_pairs(self):self.assertEqual(audit(BASE)['n_seeds'],2)
 def test_delta(self):self.assertAlmostEqual(audit(BASE)['statistics']['heldout_accuracy']['mean_delta'],-.1)
 def test_latency(self):self.assertEqual(audit(BASE)['statistics']['batch8_median_ms']['mean_delta'],1)
 def test_duplicate(self):
  x=copy.deepcopy(BASE);x['records'].append(x['records'][0])
  with self.assertRaises(ValueError):audit(x)
 def test_missing(self):
  x=copy.deepcopy(BASE);x['records'].pop()
  with self.assertRaises(ValueError):audit(x)
 def test_nan(self):
  x=copy.deepcopy(BASE);x['records'][0]['heldout_loss']=float('nan')
  with self.assertRaises(ValueError):audit(x)
 def test_bad_mode(self):
  x=copy.deepcopy(BASE);x['records'][0]['mode']='other'
  with self.assertRaises(ValueError):audit(x)
 def test_one_seed(self):
  x=copy.deepcopy(BASE);x['records']=x['records'][:2]
  with self.assertRaises(ValueError):audit(x)
 def test_sign_counts(self):self.assertEqual(audit(BASE)['statistics']['heldout_accuracy']['negative_delta_seeds'],2)
 def test_caveats(self):self.assertGreaterEqual(len(audit(BASE)['caveats']),4)
if __name__=='__main__':unittest.main()
