import json
import tempfile
import unittest
from pathlib import Path
from acceptance import verify_gpu_artifact

GOOD = {'status':'measured','gpu_measured':True,'gpu_name':'Test GPU',
        'host_to_device':{'median_ms':1.2,'effective_gib_s':3.0},
        'device_to_host':{'median_ms':1.1,'effective_gib_s':3.2}}

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'result.json'
    def check(self, data):
        self.path.write_text(json.dumps(data))
        return verify_gpu_artifact(self.path)
    def test_valid(self): self.assertTrue(self.check(GOOD)['accepted'])
    def test_skipped(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,status='skipped'))
    def test_false_measured(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,gpu_measured=False))
    def test_missing_gpu(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,gpu_name=''))
    def test_missing_transfer(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,host_to_device=None))
    def test_nan(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,host_to_device={'median_ms':float('nan'),'effective_gib_s':3}))
    def test_zero(self):
        with self.assertRaises(ValueError): self.check(dict(GOOD,device_to_host={'median_ms':0,'effective_gib_s':3}))
    def test_missing(self):
        with self.assertRaises(ValueError): verify_gpu_artifact(self.path)
    def test_symlink(self):
        target=Path(self.tmp.name)/'target';target.write_text(json.dumps(GOOD));self.path.symlink_to(target)
        with self.assertRaises(ValueError): verify_gpu_artifact(self.path)
    def test_oversize(self):
        self.path.write_text(' ' * 1_000_001)
        with self.assertRaises(ValueError): verify_gpu_artifact(self.path)

if __name__ == '__main__': unittest.main()
