import unittest
try:
    import torch
    from hna.hybrid_torch import HybridCell, training_smoke
except ImportError:
    torch = None

@unittest.skipIf(torch is None, 'PyTorch not installed')
class TestHybrid(unittest.TestCase):
    def test_shape_and_gradients(self):
        m = HybridCell(4, 8)
        out = m(torch.randn(12, 4), gpu_device='cpu')
        self.assertEqual(tuple(out.shape), (12, 1))
        out.square().mean().backward()
        self.assertTrue(all(p.grad is not None for p in m.parameters()))

    def test_learning(self):
        start, end = training_smoke(steps=80)
        self.assertLess(end, start)
