# HCCP v0.8 — cooperative compute period

HCCP is an experimental **shared CPU/GPU scheduling abstraction**, not yet a real
GPU executor. A period comprises a dependency graph, device-local queues, explicit
cross-device transfer penalties and a final merge of branch results.

- CPU and GPU tasks may overlap when their dependencies permit.
- Buffers have versioned ownership; handoff is metadata-only in this version.
- Transfer penalties are abstract ticks, not PCIe measurements.
- A per-task dependency is supported; multi-input joins and real fences are next.
- The example merge is a weighted scalar, not a trained LLM layer.
- Target runtime: Neural Machine OS, not Linux. Host compilers are temporary tools.

## Reproduce

```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/hccp.c tests/test_hccp.c -lm -o /tmp/hccp_test
/tmp/hccp_test
```

## Acceptance gates

1. Compare schedule with exhaustive optimum on small DAGs.
2. Integrate with NE-ABI and the trainable graph executor.
3. Prove matching numerical outputs on CPU and GPU.
4. Boot the NMOS kernel in QEMU and execute CPU-only graph.
5. Demonstrate actual concurrent CPU/GPU execution with hardware traces.
6. Measure p50/p95 latency, transfer bandwidth, power, and quality.

No claims of 10x acceleration or working bare-metal GPU support.
