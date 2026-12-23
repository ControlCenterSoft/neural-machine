import unittest
from neural_storage.object_fabric import Fabric

class ObjectFabricTests(unittest.TestCase):
    def test_graph_and_versions(self):
        f = Fabric()
        p = f.create("parameter", b"abc")
        a = f.create("activation", b"out", dependencies=(p,))
        self.assertEqual(f.read(a), b"out")
        self.assertEqual(f.relocate(p, "VRAM"), p)
        self.assertEqual(f.objects[p.identity].tier, "VRAM")
        p2 = f.replace(p, b"xyz")
        self.assertEqual(f.read(p2), b"xyz")
        with self.assertRaises(ValueError):
            f.read(p)
        with self.assertRaises(ValueError):
            f.create("activation", b"bad", dependencies=(p,))

    def test_checkpoint_and_integrity(self):
        f = Fabric()
        p = f.create("parameter", b"weights")
        snapshot = f.checkpoint([p])
        self.assertIn(b"weights", f.read(snapshot))
        with self.assertRaises(ValueError):
            f.replace(snapshot, b"new")
        f.objects[p.identity].payload = b"corrupted"
        with self.assertRaises(ValueError):
            f.read(p)

    def test_invalid_tier(self):
        f = Fabric()
        with self.assertRaises(ValueError):
            f.create("parameter", b"x", tier="CLOUD")

if __name__ == "__main__":
    unittest.main()
