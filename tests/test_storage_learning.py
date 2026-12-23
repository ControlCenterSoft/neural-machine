import tempfile
import unittest
from neural_storage.catalog import Catalog, ObjectRef
from learning.candidate_gate import Candidate, assess

class StorageLearningTests(unittest.TestCase):
    def test_roundtrip_dedup_and_snapshot(self):
        with tempfile.TemporaryDirectory() as root:
            store = Catalog(root)
            a = store.put(b"model-weights")
            self.assertEqual(a, store.put(b"model-weights"))
            self.assertEqual(store.get(a), b"model-weights")
            store.snapshot("baseline", {"weights": a})
            with self.assertRaises(FileExistsError):
                store.snapshot("baseline", {"weights": a})
            with self.assertRaises(ValueError):
                store.get(ObjectRef("0" * 64, 13))

    def test_candidate_gate(self):
        good = Candidate("test", "a" * 64, True, True, .9, .88, 10, 11, 0, True)
        result = assess(good)
        self.assertTrue(result["eligible_for_review"])
        self.assertFalse(result["deployment_authorized"])
        bad = Candidate("test", "a" * 64, False, True, .7, .88, 15, 11, 2, False)
        self.assertFalse(assess(bad)["eligible_for_review"])

if __name__ == "__main__":
    unittest.main()
