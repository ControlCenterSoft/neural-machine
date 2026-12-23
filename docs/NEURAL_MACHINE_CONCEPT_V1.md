# Neural Machine — Target Architecture and Research Charter
Version: 1.0 | Date: 2026-12-23 | Status: approved research direction

## Mission
Invent, implement and experimentally validate an independent AI architecture, a purpose-built Neural Machine OS (NMOS), and native Neural Data Storage (NDS). The integrated platform must optimize **quality per unit of compute, memory, energy and time** rather than merely maximizing utilization. CPU, GPU, RAM, VRAM and SSD/HDD form a coordinated heterogeneous hierarchy. Provide compatible LLM APIs for external clients.

## Foundational principles
1. The native Neural Model is a research target, not a rebranded Transformer. Establish mathematical novelty by explicit operators, trainable mechanisms, falsifiable hypotheses and independent ablations.
2. Maintain two distinct tracks: **Neural Machine Compatible** imports existing models without changing semantics; **Neural Machine Native** develops a novel Adaptive Cognitive Fabric (ACF).
3. Neural Model Bridge (NMB) imports supported open-weight models into Neural IR with full architecture, tokenizer, RoPE, normalization, attention, MoE routing and quantization metadata. Exact conversion means functional equivalence within specified numerical tolerances; it is **not** conversion into a new mathematical architecture.
4. Native conversion methods: selective reuse of compatible layers; teacher-student distillation; staged module replacement; externally indexed knowledge. Each requires measured quality retention and licensing review.
5. The execution fabric schedules DAG operations by critical path, transfer cost, device efficiency, memory residency, uncertainty and power. GPU should handle workloads where its end-to-end benefit exceeds CPU; long/short duration alone is not the decision rule. No mandatory CPU utilization.
6. Memory fabric tracks versions, residency, transfer events, lifetimes and coherency across CPU RAM and GPU VRAM. A transfer is READY only when device completion is confirmed. Never free in-use buffers after a mere timeout.
7. NDS is a **new native data-oriented storage system**, not a directory renaming scheme. Design content-addressed tensor extents, transactional manifests, versioned knowledge/state records, crash consistency, streaming prefetch, checksums, GC, snapshots and recovery. NVMe is a fast tier; HDD is principally cold storage. POSIX compatibility is optional at an adapter boundary.
8. NMOS is an **independent long-term operating system** specialized for Neural Machine: memory management, device scheduling, I/O, storage, isolation, recovery and API. A Linux-based research host is temporary and does not count as NMOS. Native GPU driver feasibility is a hard gating risk.
9. Continuous improvement includes retrieval, knowledge ingestion, code experiments, adapter training, architecture search and independent evaluation. Exploration may be autonomous in isolation; production promotion requires quality/safety gates and rollback. Never let a model grade only its own unverified output.
10. Publish standard, versioned LLM-compatible endpoints (including OpenAI-style APIs), with authentication, audit, resource isolation and observable performance.

## Research hypotheses (unproven)
H1: heterogeneous DAG execution improves p95 or energy/answer for a measurable workload vs optimized GPU-only.
H2: residency-aware NDS reduces transfer volume and startup latency on repeated or sparse workloads.
H3: ACF dynamic routing plus external memory improves quality/compute or knowledge-update cost vs matched Transformer.
H4: selective transplantation and distillation reduce training cost to reach target quality compared with native training from scratch.
H5: purpose-built NMOS yields a reproducible system-level advantage over tuned Linux on identical hardware.

## Required experimental controls
- Compare identical data, tokenizer, prompt set, output length, precision, hardware and batch/concurrency.
- Exact-import track: logits and token-level parity plus p50/p95 TTFT, tokens/s, RAM, VRAM, PCIe traffic, power, energy/token and reliability.
- Native-model track: compare same training data/tokens, compute budget, model size, evaluation suite and hyperparameter search budget. Report confidence intervals and failures.
- Compare CPU-only, GPU-only, hybrid, hybrid+NDS; include optimized baselines, not artificially weak ones.
- Distinguish synthetic estimates, CPU measurements, physical GPU measurements and externally validated quality.
- No universal performance claim without independent benchmark evidence.

## Implementation stages and acceptance gates
P0: preserve/review existing prototype evidence; establish tests and hardware access.
P1: NMB 0.1 + Neural IR + reference executor; import a small open-weight Transformer with verified numerical parity.
P2: ACF 0.1 small trainable model; match Transformer training/evaluation budgets; ablate routing and external memory.
P3: CPU/GPU runtime with actual CUDA events, pinned buffers, residency, failures and benchmarks.
P4: NDS block device prototype with crash-injection and recovery tests, measured against ext4/XFS and object stores.
P5: NMOS bootable kernel in isolated VM, with memory, scheduler, storage, security and recovery; separate physical GPU driver gate.
P6: autonomous research loop, independent evaluator, safe promotion/rollback, compatible LLM API.
P7: system-level integrated acceptance against strong open baselines.

## Non-negotiable engineering controls
- No fabricated results, benchmark numbers, training claims or percentages. Report evidence and test commands.
- No production infrastructure changes for research; no destructive changes or deleting existing LLM weights.
- No credentials, private IPs, tokens, private keys or internal hostnames in public repository.
- Respect model and dataset licenses, provenance and privacy.
- Keep an append-only experiment log with source revisions, hardware specs, dataset hashes, seeds, environment and artifacts.
- Distinguish design completion from code completion, hardware validation and product readiness.
- Preserve reproducibility, signed releases, least privilege and rollback.

## Current evidence boundary
Earlier prototypes explore CPU/GPU scheduling, memory residency, event state machines, watchdog and content-addressed checkpoints. These are **not** evidence of a native bootable NMOS, native on-disk NDS, trained ACF, physical GPU speedup or superior model intelligence. All such claims require new verification.

## Decision
Proceed with dual-track NMB-compatible import and independently trainable ACF-native research, while designing NDS and NMOS in parallel. Do not make native OS availability a blocker for scientific model evaluation.


## Reference hardware and target (owner confirmation, 2026-12-23)
- Two Xeon E5-2696 CPUs (exact variant/NUMA unverified), **256 GB RAM**, modified RTX 2080 Ti nominal 22 GB VRAM, 2 TB NVMe. Hardware specifications and throughput remain to be independently measured.
- Research goal: approach >400 GB artifact model quality on defined task suites with a target 15–30 tokens/s, not a claim of universal equivalence.
- Investigate 4–8 GB resident active core, sparse specialists, 256 GB warm RAM tier and NVMe cold knowledge/parameter tier. Avoid rereading full model artifacts per token.
- Keep quality and throughput separate: a 400 GB artifact size is not a quality metric. Require comparisons against tuned small dense LLM, MoE and retrieval baselines.
- Enforce bandwidth and cache-miss budgets; 256 GB RAM does not substitute for GPU VRAM. See `docs/HARDWARE_MATH_V1.md` and updated master prompt.
