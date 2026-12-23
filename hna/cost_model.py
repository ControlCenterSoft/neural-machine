"""Measured-cost-ready scheduling primitives. No claims of actual GPU concurrency."""
from dataclasses import dataclass
from typing import Dict, Iterable, Tuple

@dataclass(frozen=True)
class Op:
    name: str
    deps: Tuple[str, ...]
    cpu_ms: float
    gpu_ms: float
    output_bytes: int = 0

@dataclass(frozen=True)
class Platform:
    transfer_gbps: float = 10.0
    transfer_overhead_ms: float = 0.05
    gpu_launch_ms: float = 0.02

    def transfer_ms(self, nbytes: int) -> float:
        if self.transfer_gbps <= 0 or self.transfer_overhead_ms < 0:
            raise ValueError('invalid platform costs')
        return self.transfer_overhead_ms + nbytes / (self.transfer_gbps * 1e6)

def schedule_ops(ops: Iterable[Op], platform=Platform(), mode='hybrid'):
    """Deterministic list scheduling with edge transfers and one compute queue/device.

    This is a conservative simulator: transfer engines and memory capacities are
    not modeled; output is not a prediction of real latency.
    """
    if mode not in ('cpu', 'gpu', 'hybrid'):
        raise ValueError('invalid mode')
    ops = list(ops)
    names = {op.name for op in ops}
    if len(names) != len(ops):
        raise ValueError('duplicate operation')
    if any(op.cpu_ms < 0 or op.gpu_ms < 0 or op.output_bytes < 0 for op in ops):
        raise ValueError('negative cost')
    if any(d not in names for op in ops for d in op.deps):
        raise ValueError('missing dependency')
    remaining = {op.name: op for op in ops}
    done: Dict[str, tuple] = {}
    free = {'cpu': 0.0, 'gpu': 0.0}
    trace = []
    while remaining:
        choices = []
        for op in remaining.values():
            if not all(d in done for d in op.deps):
                continue
            for device in (('cpu', 'gpu') if mode == 'hybrid' else (mode,)):
                ready = max((done[d][1] + (platform.transfer_ms(done[d][2])
                    if done[d][0] != device else 0.0) for d in op.deps), default=0.0)
                start = max(ready, free[device])
                cost = op.cpu_ms if device == 'cpu' else op.gpu_ms + platform.gpu_launch_ms
                choices.append((start + cost, start, op.name, device))
        if not choices:
            raise ValueError('cyclic graph')
        end, start, name, device = min(choices)
        op = remaining.pop(name)
        done[name] = (device, end, op.output_bytes)
        free[device] = end
        trace.append(dict(op=name, device=device, start_ms=start, end_ms=end))
    return dict(makespan_ms=max((x[1] for x in done.values()), default=0.0), trace=trace)
