# Neural Machine — Feasibility Gate 01: 256 GB RAM and 22 GB VRAM
Date: 2026-12-23 | Status: analytical research, **not benchmark results**

## Goal
Find an implementable path toward task-specific quality of much larger model artifacts (400 GB+) with 15–30 tokens/s on 2× Xeon E5-2696, 256 GB RAM, modified RTX 2080 Ti 22 GB and 2 TB NVMe. The model's actual intelligence must be measured independently of its artifact size.

## Three critical bandwidth ceilings
Assume, **only for sensitivity calculations**, effective VRAM=185 GB/s, RAM=40 GB/s, PCIe=12 GB/s, NVMe=3.5 GB/s. Real values are unknown. For per-token traffic Wv, Wr, Wp, Wd, the idealized time lower bound is:
T >= max(Wv/Bv, Wr/Br, Wp/Bp, Wd/Bd).
This assumes all transfers overlap perfectly; real critical paths may add them and include GPU compute, CPU compute, routing, KV-cache, launch/sync, faults and thermal throttling.

| Target | VRAM traffic max | RAM traffic max | PCIe traffic max | NVMe traffic max |
|---|---:|---:|---:|---:|
| 15 tok/s | 12.33 GB/token | 2.67 GB/token | 0.80 GB/token | 233 MB/token |
| 20 tok/s | 9.25 GB/token | 2.00 GB/token | 0.60 GB/token | 175 MB/token |
| 30 tok/s | 6.17 GB/token | 1.33 GB/token | 0.40 GB/token | 117 MB/token |

**These are independent necessary ceilings, not sufficient conditions.** Operating close to all ceilings simultaneously leaves no budget for computation, dependent transfers, or variance. For 30 tok/s, a practical research budget should aim for far less than 117 MB of disk traffic/token, ideally approximately zero in warm steady-state decode.

## Why a 400 GB artifact is not a 400 GB active model
A dense 400 GB artifact fully read per token from 3.5 GB/s NVMe needs at least 114.3 seconds/token, <0.009 tok/s. 256 GB RAM cannot hold it all. A small 4–8 GB resident neural core, RAM-resident specialists, and NVMe-resident rarely used modules can reduce active traffic. But the resulting model is **not automatically equivalent in intelligence** to the large dense model.

## Proposed experiment matrix
1. Dense baseline: small licensed model, GPU-only, warm/cold, quality and throughput.
2. Same baseline + retrieval: RAM/NVMe knowledge, quantify retrieval hit rate, quality and first-token latency.
3. CPU/GPU split: compare GPU-only, CPU-offload and concurrent hybrid on identical kernels.
4. Sparse specialist route: choose experts once per task vs once per token; measure churn and cache misses.
5. Native ACF 0.1: trainable router, persistent memory, modular compute; matched-parameter and matched-training-FLOP Transformer control.
6. Import via Neural Model Bridge: verify logits/token parity before optimization or any architectural replacement.

## Go/no-go
- First gate: reproduce model-import parity and baseline quality.
- Second gate: read-only actual GPU, RAM, NUMA, PCIe and NVMe measurement with provenance.
- Third gate: 15 tok/s warm decode on specified prompts with no regression in quality vs a named compact baseline.
- Fourth gate: 30 tok/s on defined tasks without pathological cold-expert misses.
- Fifth gate: task-specific quality approach to a named >400 GB artifact model under independently reviewed evaluation.
- NMOS and NDS are developed in parallel; neither may be claimed native until boot, mount, crash recovery and driver tests pass.

## Reproducible calculation
Run `python3 -m unittest -v tests.test_bandwidth_budget`. The module is `research/bandwidth_budget.py`. The code is analytical, not a simulator of actual CUDA execution. Never use these ceilings as achieved performance.

## Review
/expert: Optimize for warm-resident experts, NUMA-aware RAM access, and measured end-to-end critical paths.
/devil: The strongest objection is that model quality is not determined by storage capacity; quality can be far below a 400 GB teacher even when speed goals are met.
/genius: Test whether task-level expert selection plus a small persistent core and external associative memory breaks the quality/active-byte tradeoff on defined tasks.
