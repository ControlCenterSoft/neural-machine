import unittest
from hna.cost_model import Op, Platform, schedule_ops

class TestCostModel(unittest.TestCase):
    def test_independent_parallelism(self):
        ops = [Op('a', (), 1, 100), Op('b', (), 100, 1)]
        p = Platform(gpu_launch_ms=0)
        self.assertEqual(schedule_ops(ops, p, 'hybrid')['makespan_ms'], 1)
        self.assertEqual(schedule_ops(ops, p, 'cpu')['makespan_ms'], 101)

    def test_transfer_penalty(self):
        ops = [Op('a', (), 1, 100, 100_000_000), Op('b', ('a',), 100, 1)]
        p = Platform(transfer_gbps=1, transfer_overhead_ms=0, gpu_launch_ms=0)
        result = schedule_ops(ops, p)
        self.assertEqual(result['trace'][-1]['device'], 'cpu')

    def test_invalid_graph(self):
        with self.assertRaises(ValueError):
            schedule_ops([Op('a', ('b',), 1, 1)])
        with self.assertRaises(ValueError):
            schedule_ops([Op('a', ('b',), 1, 1), Op('b', ('a',), 1, 1)])

    def test_empty(self):
        self.assertEqual(schedule_ops([])['makespan_ms'], 0)
