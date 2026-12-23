# Neural Machine — research protocol v0.5

## Hypothesis
A dependency-aware heterogeneous scheduler can reduce **end-to-end** latency for
graphs with genuinely independent CPU-suitable and GPU-suitable operations.
This is not a claim that one transformer decode step is 10x faster.

## Status
- HNA v0.4: trainable dual-path PyTorch reference; CPU smoke tests.
- HNA v0.5: deterministic transfer-aware cost-model simulator and unit tests.
- Not yet implemented: concurrent real CPU/CUDA execution, memory coherence
  protocol, novel trainable language architecture, independent OS or GPU driver.

## Reproduce
Python 3.10+:
```bash
python -m unittest discover -s tests -v
```
PyTorch is optional for the cost-model tests. Neural tests require PyTorch.

## Acceptance criteria for a future hardware benchmark
1. Compare CPU-only, GPU-only, static split, dynamic split on identical outputs.
2. Report p50/p95 wall time, throughput, memory usage, energy, PCIe traffic.
3. Include warm-up, explicit device synchronization, confidence intervals.
4. Match task quality, parameter counts and evaluation sets where applicable.
5. Preserve raw traces and environment metadata, with secrets removed.
6. Treat simulator output as synthetic, not a measured speedup.

## Safety
No production credentials, hostnames, addresses, configuration, or data.
Run experimental workloads only on isolated authorized hardware.
