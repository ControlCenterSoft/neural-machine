# Hardware and Mathematical Feasibility — v1.0 (2026-12-23)

**Evidence:** hardware profile supplied by project owner. No measured throughput on this host. All bandwidth examples below are **assumptions**, not GPU benchmarks.

## Reference configuration
| Component | Owner-supplied specification | Uncertainty |
|---|---|---|
| CPU | 2 x Xeon E5-2696 | Exact version, clock, NUMA, RAM channels |
| RAM | **256 GB** | Frequency, channels, sustainable bandwidth |
| GPU | modified RTX 2080 Ti, nominal 22 GB VRAM | Effective bandwidth, stability, CUDA driver |
| Storage | 2 TB NVMe | Sustained sequential/random bandwidth, latency |
| Interconnect | To be measured | PCIe generation, width, topology |

## Goals and non-goals
- **Research target:** task-specific quality approaching much larger model artifacts (400 GB or more), at **15–30 tokens/s** in a defined warm single-user decode scenario.
- **Not assumed:** 400 GB of weights equals a particular level of intelligence; storing more data equals more learned ability; HDD/NVMe behaves like VRAM; total model size equals active model size.
- Quality, latency, throughput, memory footprint, training cost, reliability and energy are **independent axes**.

## Bounds
Let W be active bytes read from GPU VRAM per generated token, Bv effective VRAM bandwidth, D bytes of cold disk reads per token, Bd effective disk bandwidth, C compute time, P PCIe/RAM transfers and S scheduling/synchronization overhead.

Idealized optimistic lower bound:
`T_token >= max(W/Bv, D/Bd, C)` (only when those paths can overlap).

More realistic critical path is measured on the operation DAG, including serial dependencies, PCIe traffic, KV cache, prefetch misses, NUMA and overhead. Never use `max` if actual dependencies force addition.

Assume Bv=185 GB/s and Bd=3.5 GB/s solely for illustration:
| Active VRAM weight read per token | VRAM-only bandwidth ceiling |
|---|---|
| 2 GB | 92.5 tokens/s |
| 4 GB | 46.25 tokens/s |
| 6 GB | 30.83 tokens/s |
| 8 GB | 23.125 tokens/s |
| 12 GB | 15.42 tokens/s |
| 16 GB | 11.56 tokens/s |

| Disk read per token | Disk-only bandwidth ceiling |
|---|---|
| 0.1 GB | 35 tokens/s |
| 0.5 GB | 7 tokens/s |
| 1 GB | 3.5 tokens/s |
| 4 GB | 0.875 tokens/s |
| 400 GB | 0.00875 tokens/s |

For 30 tokens/s, **disk bytes/token <= ~117 MB** at 3.5 GB/s, even under ideal conditions. For 15 tokens/s, <= ~233 MB/token. Both are upper bounds for the disk portion, not viable operating budgets: reserve margin for latency, computation and other I/O.

For 30 tokens/s at 185 GB/s VRAM effective, active weight reads must be <= ~6.17 GB/token before other costs; for 15 tokens/s <= ~12.33 GB/token. This does **not** imply a 6 GB resident model achieves 30 tokens/s.

## Capacity and tiering
- 22 GB VRAM must be partitioned between weights, KV cache, temporary tensors and allocator overhead. Initial 4–8 GB core target leaves headroom but actual available budget must be measured.
- 256 GB RAM can hold a substantial warm specialist/knowledge cache; it cannot simultaneously contain an uncompressed 400 GB artifact.
- 2 TB NVMe is a cold/warm source for experts, indices, training examples and checkpoints. For token-level dynamic routing, reuse and prefetch are essential.
- Distinguish storage of facts (retrieval) from trained parameters (weights). More indexed data does not automatically improve reasoning quality.

## First falsifiable experiment
A. Tuned compact dense model, GPU-only.
B. Same model + retrieval with RAM/NVMe tier.
C. Same model + CPU/GPU split with transfer and NUMA measurements.
D. Trainable ACF core + sparse specialists and memory, matched training compute.
E. Larger sparse MoE with active-parameter constraints.

Measure cold/warm p50/p95 TTFT, tokens/s, exact bytes moved per token, cache hit rate, memory, energy per correct answer, quality on held-out tasks and reliability. Fix random seeds, prompt set, output lengths, batch, quantization and dataset provenance.

## Hardware verification checklist
- Identify exact Xeon SKU/version, NUMA topology, RAM channels, RAM bandwidth.
- Run read-only `nvidia-smi` and CUDA capability diagnostics once access is authorized.
- Measure GPU sustained bandwidth and kernel efficiency, pinned vs pageable PCIe transfers, concurrent streams.
- Measure sustained NVMe reads, 4k random reads, temperatures, page cache impact and endurance.
- Confirm actual VRAM capacity and stability of modified card under prolonged tests.
- Do not change production models, SSH, Proxmox or storage for research benchmarks without explicit approval.

## Decision
Prioritize a **small resident core + retrieval + warm RAM specialists**. Treat large sparse experts as a second experimental track. Develop NDS and NMOS in parallel, but require evidence of a model/runtime advantage before costly native GPU driver development.
