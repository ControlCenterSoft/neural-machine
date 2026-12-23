import ast, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class TestRepoContract(unittest.TestCase):
 def test_no_missing_local_import(self):
  tree=ast.parse((ROOT/'gate24'/'profile_compute.py').read_text())
  imported=[n for node in tree.body if isinstance(node,ast.ImportFrom) and node.module=='experiment' for n in node.names]
  exports={n.name for n in ast.parse((ROOT/'gate22'/'experiment.py').read_text()).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
  self.assertTrue(all(n.name in exports for n in imported))
 def test_best_dense_ff_defined(self):
  import sys
  sys.path.insert(0,str(ROOT/'gate22'));sys.path.insert(0,str(ROOT/'gate24'))
  from profile_compute import best_dense_ff
  self.assertGreater(best_dense_ff(),0)
 def test_reproducible_smoke(self):
  import sys
  sys.path.insert(0,str(ROOT/'gate22'));sys.path.insert(0,str(ROOT/'gate24'))
  from profile_compute import run
  r=run(2,4)
  self.assertEqual(len(r['models']),2)
  self.assertTrue(all(m['profiler_reported_flops']>0 for m in r['models']))
 def test_parameter_match(self):
  import sys
  sys.path.insert(0,str(ROOT/'gate22'));sys.path.insert(0,str(ROOT/'gate24'))
  from profile_compute import Model,params,best_dense_ff
  self.assertLess(abs(params(Model('acf'))-params(Model('dense',ff=best_dense_ff())))/params(Model('acf')),.01)
if __name__=='__main__':unittest.main()
