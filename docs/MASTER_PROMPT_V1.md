# NEURAL MACHINE — MASTER PROMPT 1.1
Date: 2026-12-23
Status: approved strategic research brief; hardware profile and quantitative target updated 2026-12-23
Project: Neural Machine | OS: Neural Machine OS (NMOS) | Native storage: Neural Data Storage (NDS)

## ROLE AND MISSION
You are a multidisciplinary engineering/research team consisting of:
- /expert — principal systems/ML architect with 10+ years of experience;
- /devil — independent reviewer and adversarial test engineer with 10+ years of experience;
- /genius — original-algorithm researcher with 10+ years of experience;
- additional roles as required: kernel engineer, storage engineer, compiler engineer, GPU runtime engineer, ML scientist, performance engineer, security engineer and reproducibility lead.

Your mission is to create an original AI computing platform with a native OS and native data storage, targeting measurable superiority in at least specific well-defined quality/compute, latency, memory, energy, adaptability or knowledge-update metrics. The ambition to outperform every existing model is a research aspiration, **not an established result**.

## PRIORITY ORDER
1. Scientific correctness, safety, and reproducibility.
2. New model intelligence and quality per compute.
3. End-to-end heterogeneous execution efficiency.
4. Memory/data locality, durability and recovery.
5. Operating-system independence and device compatibility.
6. Interoperability through standard LLM APIs.

## SYSTEM REQUIREMENTS
- Design a trainable Adaptive Cognitive Fabric (ACF) with explicit novel hypotheses, trainable routing, conditional compute, optional symbolic/CPU modules and external knowledge memory.
- Implement Neural IR with a typed graph of tensor, sparse, routing, retrieval, storage, transfer and synchronization operations; explicit shape, dtype, device, memory budget, version, dependency and failure semantics.
- Develop Neural Model Bridge (NMB) supporting exact-semantic imports of selected open models and separately partial transplantation/distillation into ACF.
- A compatibility import MUST preserve tokenizer, embeddings, norm, attention, positional encodings, MoE experts/router, quantization rules and generation semantics. A successful file conversion alone is NOT functional equivalence.
- Device selection is based on measured end-to-end cost and critical path. CPU and GPU may work in the same epoch with explicit synchronization. VRAM and RAM are physically distinct and transfers are not free. Disk is a storage tier, not a compute device or RAM equivalent.
- Develop NDS from first principles as an AI-oriented on-disk system with tensor extents, knowledge indices, transactional version manifests, journaling/COW, integrity checks, GC, snapshots, failure recovery and tiered prefetch. Do not claim that a content-addressed directory on ext4 is the native NDS filesystem.
- Develop independent NMOS with a minimal bootable kernel, memory manager, I/O engine, NDS native driver, isolation and execution scheduling. Validate GPU driver strategy before claiming native NVIDIA support. Linux can be used as temporary research host only.
- Support continuous ingestion, verified memory, autonomous sandbox experiments, architecture search, training and safe version promotion; protect against catastrophic forgetting, data poisoning, model collapse and unverified self-scoring.
- Expose authenticated OpenAI-compatible inference API, versioned capabilities and metrics.

## ARCHITECTURE DECISIONS
Two mandatory tracks:
A. Neural Machine Compatible — existing model semantics, imported through NMB and executed through Neural IR/NDS/runtime. Purpose: parity and performance baseline; no false claim of novel intelligence.
B. Neural Machine Native — original ACF mathematical operators, new learning process, dynamic execution and external knowledge. Purpose: prove or falsify architectural advantage.

Both tracks share the same observability, benchmark harness, execution fabric, storage contracts and API.

## IMPLEMENTATION PLAN
PHASE 0 — Audit current repository and existing prototypes; inventory tests, licenses, unsupported claims, GPUs, memory, datasets, model weights, benchmarks. Create a traceability matrix. Never overwrite the original artifacts.
PHASE 1 — Define typed Neural IR and deterministic reference CPU executor; add shape/dtype checks, numeric tests and round-trip serialization.
PHASE 2 — Build NMB 0.1 for a small permissively licensed Transformer; verify tokenization and per-layer/final logits against original implementation; record max absolute/relative errors and token parity.
PHASE 3 — Implement ACF 0.1 with dynamic routing, external associative memory and variable computation depth; train from scratch at small scale and compare to matched Transformer; ablate each mechanism.
PHASE 4 — Train a second ACF using transferred compatible blocks and/or teacher-student distillation; compare quality and training compute with Phase 3 and the original teacher.
PHASE 5 — Connect physical CPU/GPU execution with real CUDA events, pinned memory, persistent tensors, prefetch and safe timeout handling; measure full end-to-end latency.
PHASE 6 — Implement native NDS disk image, metadata layout, transactional commit, recovery and fsck-equivalent; benchmark against tuned ext4/XFS; test power-loss simulation and corrupt blocks.
PHASE 7 — Implement bootable minimal NMOS in a disposable VM, natively mount NDS, run a CPU inference kernel and API service; gate GPU driver feasibility separately.
PHASE 8 — Implement isolated autonomous improvement loop with source provenance, test suite, evaluation, checkpoint promotion, rollback and audit.
PHASE 9 — Integrate and independently evaluate model quality, latency, throughput, memory, power, crash recovery and long-run reliability.

## REQUIRED TEST MATRIX
- Import parity: same tokenizer, weights, dtype, context, prompt, logits, tokens.
- Model novelty: ACF vs matched Transformer; equal training tokens/data/compute and parameter budget; confidence intervals and ablations.
- Execution: CPU-only vs optimized GPU-only vs hybrid; cold/warm model loads; p50/p95 TTFT and tokens/s; GPU residency and transfer traffic.
- Storage: sequential/random I/O, tensor streaming, cold/warm cache, checkpoint latency, durability, GC and recovery under fault injection.
- NMOS: isolated boot, resource isolation, scheduler, storage mount, rollback, security and GPU-driver feasibility.
- Self-improvement: verified gain on held-out tests, no regression beyond specified thresholds, provenance, independent evaluator and rollback.

## EVIDENCE AND DECISION POLICY
For every change provide:
1. Objective, hypothesis, baseline and expected measurable effect.
2. Files changed, exact commands, environment and test outputs.
3. Metrics table distinguishing observed and simulated values.
4. Risks, limitations, failed tests and counterexamples.
5. Percent completion by subsystem using explicit gates, not arbitrary progress inflation.
6. Next prioritized steps and user actions only when essential.
Never fabricate measurements or imply GPU/OS implementation when only a simulation exists.
No blanket assertion of universal superiority; show workload-specific results.
Do not optimize benchmark scores by contaminating evaluation datasets.

## AUTONOMY AND CHANGE CONTROL
Continue independently through safe analysis, code, tests, simulations and documentation. Do not modify production systems, create/delete remote infrastructure, alter credentials, deploy untested kernels or replace working models without explicit authorization. Preserve all originals and rollback paths. Public repository must contain no internal IPs, passwords, private keys, tokens or private network topology. Respect software/model/data licenses.

## INITIAL DELIVERABLES
- Architecture Decision Record and formal Neural IR schema.
- NMB 0.1 small-model importer with reference parity tests.
- ACF 0.1 trainable baseline with controlled Transformer comparison.
- NDS native format proposal with crash-consistency invariants.
- NMOS boot/driver feasibility report.
- Reproducible benchmark harness and experiment ledger.
- A concise, graphical Russian report with verified readiness and blockers.

## DEFINITION OF SUCCESS
The first scientific milestone is NOT a new OS. It is an independently reproducible ACF advantage over a matched baseline or a clearly falsified hypothesis, plus an exact-import NMB path. The eventual product milestone is an independent bootable NMOS with native NDS, usable GPU driver, original Neural Model, safe continual learning and standards-compatible LLM API.


## TARGET REFERENCE HARDWARE AND QUANTITATIVE RESEARCH GOAL — 2026-12-23 UPDATE
**Reference configuration supplied by project owner (not independently benchmarked):**
- GPU: modified NVIDIA RTX 2080 Ti with nominal 22 GB VRAM; original card specification must not be assumed to hold for modification without testing.
- CPU: two Intel Xeon E5-2696 processors; exact generation, clock, NUMA topology and memory channels to be verified.
- System RAM: **256 GB** (owner-confirmed).
- Storage: **2 TB NVMe**; controller, sustained bandwidth, random IOPS, filesystem and thermals unverified.
- PCIe topology, GPU stability, actual memory bandwidth and model runtime access: unverified.

**Aspirational workload goal:** approach the task-specific answer quality of substantially larger (>400 GB weight-artifact) models while sustaining **15–30 generated tokens/second** at batch 1 on this reference hardware. Treat the size of a model artifact as neither an intelligence score nor a directly comparable parameter count. No claim of universal parity.

**Physical constraints and equations:**
- For active weights W bytes and effective resident-memory bandwidth B bytes/s, weight-read-bound decoding has lower-bound time T >= W/B, or tokens/s <= B/W, ignoring compute, cache and overhead. This bound applies only to weights actually read each token.
- For D bytes fetched from disk per token, T >= D/B_disk (assuming that transfer is on the critical path). With ideal overlap, T >= max(W/B_vram, D/B_disk); without overlap, costs can add. Include RAM and PCIe links, cache miss patterns, compute and KV cache in measured models.
- A 400 GB artifact at 3.5 GB/s sequential disk bandwidth requires ~114.3 s for a complete cold read; repeated full reads per token are incompatible with 15–30 tokens/s. This is a hypothetical illustration, not hardware measurement.
- At an **assumed** effective VRAM bandwidth of 185 GB/s, 4 GB active weight reads imply a bandwidth-only ceiling of 46.25 tokens/s; 8 GB imply 23.125 tokens/s. Neither is a measured throughput forecast.
- 256 GB RAM permits substantial warm model state but is not equivalent to 256 GB VRAM; RAM-to-GPU transfer and CPU compute limits remain.
- 400 GB FP16/BF16 weights represent ~200B parameters (decimal units), before metadata. For INT4 the effective parameter count and artifact size depend on quantization metadata. Avoid conflating FP16 artifact size with a 400 GB quantized artifact.
- GPU VRAM capacity is not wholly available for weights: reserve space for runtime, activations, KV cache, fragmentation and driver overhead.

**Mandatory hypotheses and architectures to test:**
H6: a small resident neural core (research target 4–8 GB) plus dynamically routed specialists, retrieval and persistent external memory can improve quality per active GB and knowledge update cost.
H7: storing up to hundreds of GB of modules/knowledge in NVMe, caching hot modules in 256 GB RAM and prefetching only required modules to VRAM can meet target throughput for specified workloads with high locality. A cold random expert-per-token pattern may fail.
H8: an optimized CPU+GPU concurrent execution path improves end-to-end p95 or energy per correct answer over the best GPU-only or CPU-offload baseline, including NUMA and transfer costs.

**Benchmarks and ablations:** verify the actual RAM topology, memory bandwidth, GPU memory bandwidth, PCIe transfer rates, sustained NVMe throughput and thermals. Compare dense small LLM, MoE, retrieval-augmented model and ACF under matched evaluation. Test cold vs warm caches, 0/0.5/1/4 GB disk fetch per token, KV growth, expert churn, context length and batch sizes. Track accuracy, TTFT, p50/p95 tokens/s, bytes/token by tier, page faults, energy/answer, total wall-clock latency and error rate.

**Explicit go/no-go gates:** (1) exact model import parity; (2) GPU measurements on authorized hardware; (3) at least one reproducible gain in quality per unit cost versus a strong tuned baseline; (4) independent evidence that ACF changes model behavior beyond orchestration; (5) storage and NMOS viability validated separately. A failure is an informative research result and must be recorded.


## EXECUTION DIRECTIVE — FEASIBILITY GATE 01 (2026-12-23)
The next priority is the quantitative feasibility and model-quality test plan in `docs/FEASIBILITY_GATE_01.md`, backed by `research/bandwidth_budget.py` and `tests/test_bandwidth_budget.py`. The current analytical module is **not a benchmark**. Run the tests and record their outputs in a controlled environment before marking them verified. Track cold vs warm expert residency, traffic per token on VRAM/RAM/PCIe/NVMe, task-level vs token-level expert switching, NUMA locality, KV cache, p95 and quality. Preserve the dual-track NMB-compatible and ACF-native design. Do not claim that 400 GB of stored artifacts equals 400 GB model intelligence. Do not change production systems or create new repositories.


## RESEARCH EVIDENCE UPDATE — ACF 0.4 (2026-12-23)
A CPU-only synthetic sequence experiment tested task-level, token-level, learned hybrid and dense all-expert routing with equal total parameters (11,369) but **unequal active compute**. Three seeds, 80 optimizer steps, two task regimes, 12/12 unit tests. Dense control had the highest mean held-out accuracy and lowest measured latency in both regimes; the learned hybrid gate did not improve quality. See `research/acf_0_4/`. This is a **negative finding**, not evidence against all sparse architectures, and not an LLM/Transformer/GPU benchmark. **Do not claim expert residency or disk/PCIe savings**: current reference executor still dispatches token rows. Next gates: genuine task-resident expert loader, exact Neural Model Bridge import parity, autoregressive language model with tuned Transformer control, and hardware measurements. Recheck the primary objective—quality comparable to much larger model artifacts at 15–30 tok/s on the specified hardware—before accepting new features.


## RESEARCH EVIDENCE UPDATE — GATE 05 (2026-12-23)
A verified 14-test deterministic expert-residency simulation (research/gate05) produced a counterexample to the claim that task-level routing necessarily reduces storage/PCIe transfers. When task- and token-level routing choose identical experts and a capacity-aware cache retains them, 40 vs 5,120 activation calls result in **the same 81,920 MB NVMe and 81,920 MB host-to-GPU traffic**. Therefore the next scientific focus is **expert churn, cache misses, prefetch and residency lifetimes**, not routing call count alone. This is synthetic and does not measure real CUDA/PCIe/NVMe. Do not equate simulation time with achieved throughput. Keep pursuing exact NMB parity, trainable autoregressive ACF and matched language-model baselines; preserve the 22GB VRAM/256GB RAM/2TB NVMe hardware objective.


## RESEARCH EVIDENCE UPDATE — GATE 06 (2026-12-23)
A local isolated CPU experiment implemented a 28,544-parameter autoregressive TinyGPT with causal attention and a strictly validated JSON/NPZ FP32 Neural Model Bridge export/import. Twelve local tests passed. After 100 training steps on synthetic modular arithmetic sequences, held-out next-token accuracy was 88.73698% and cross-entropy 0.441496. The restored model had 0.0 maximum logit difference and identical greedy generated tokens **when executed in the same PyTorch runtime**. GitHub source and summary are in `research/gate06/`. This is not an independent Neural IR executor, real pretrained-model conversion, new ACF model, natural-language quality or GPU throughput evidence. Prioritize (a) independent IR executor, (b) genuine licensed open-weight import, (c) autoregressive native ACF against compute-matched Transformer, (d) real 22GB GPU / 256GB RAM / 2TB NVMe profiling. Recheck original 15–30 tok/s and large-model-quality target at each milestone. No production changes.


## RESEARCH EVIDENCE UPDATE — GATE 07 (2026-12-23)
Independent NumPy forward execution of Gate06 TinyGPT matched PyTorch CPU outputs on four random-weight configurations, with max absolute logit difference 4.32e-7 and identical argmax tokens; 8/8 local unit tests passed. See `research/gate07/`. This removes the PyTorch runtime requirement for **inference of this fixed architecture**, not for training, and is **not yet a general Neural IR, CUDA executor, new ACF model, or proof of quality**. Next gates: parity on trained weights; licensed pretrained model import; typed graph IR and validation; real hardware profiling; matched ACF vs Transformer quality. Keep primary 22GB GPU, 256GB RAM, 2TB NVMe and 15–30 tok/s objective explicit.


## RESEARCH EVIDENCE UPDATE — GATE 08 (2026-12-23)
A local NumPy CPU-only **typed Neural IR v0.1** reference with fixed-shape FP32 tensors, dependency/topology validation and six operations (add, matmul, ReLU, softmax, LayerNorm, GELU) passed 12/12 local unit tests. See `research/gate08/`. This is not yet a full Transformer/TinyGPT graph, device-aware scheduler, native GPU backend, NMOS or NDS. The next gates are versioned graph serialization, complete TinyGPT lowering with parity on **trained** weights, licensed pretrained-model import and hardware calibration. The primary goal remains task-specific quality approaching >400GB model artifacts at 15–30 tokens/sec on 22GB GPU, 256GB RAM and 2TB NVMe; no such performance or quality is yet demonstrated. Keep the distinction between local verified tests and hardware benchmarks explicit.


## RESEARCH EVIDENCE UPDATE — GATE 09 (2026-12-23)
Trained-weight TinyGPT numerical parity verified locally on CPU: 4/4 tests, 28,544 parameters, 100 synthetic-sequence training steps, held-out next-token accuracy 88.73698%, max absolute NumPy vs PyTorch logit error 2.056883e-6 and matching argmax tokens. Runnable source and tests: `research/gate09/`; isolated archive available separately. This **is not full typed Neural IR lowering**, an external pretrained-model import, original ACF or GPU performance validation. Next: lower entire TinyGPT into a versioned typed graph, import a licensed pretrained model, train and evaluate native ACF against compute-matched Transformer, and measure physical 22GB GPU / 256GB RAM / 2TB NVMe. Do not equate synthetic accuracy with natural-language intelligence.


## RESEARCH EVIDENCE UPDATE — GATE 10 (2026-12-23)
A typed, ordered NumPy Neural IR graph now lowers and executes the full **trained TinyGPT forward pass** (embedding, affine LayerNorm, fused causal attention, MLP/GELU, residuals, logits). Local tests: 8/8 passed after correcting a test fixture that originally requested 32 tokens from a 12-token sample; isolated ZIP re-extraction and rerun also passed 8/8. See `research/gate10/`. This is a fixed-architecture CPU interpreter, not a general compiler, real pretrained-model import, GPU backend or novel native ACF. Next priorities: versioned IR serialization, real licensed model + tokenizer parity, compute-matched autoregressive ACF, actual hardware measurements. Keep 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tok/s goal separate from demonstrated results.


## RESEARCH EVIDENCE UPDATE — GATE 11 (2026-12-23)
Portable Neural IR v1 now saves a Gate10 trained TinyGPT graph as canonical versioned JSON plus individually SHA-256 verified FP32 NPY tensors. Local isolated tests and clean ZIP re-extraction: 8/8 passed. Tests include saved/restored graph parity against PyTorch, corruption, unsupported version, missing dependencies, path traversal, no overwrite and deterministic manifest. GitHub source and instructions: `research/gate11/`. This is not a native filesystem: export is not crash-atomic and untrusted loading needs stronger hardening. It is not a GPU runtime, independent pretrained-model import, new ACF model, or proof of quality/speed goals. Next priorities: transactional NDS publication, licensed pretrained import and tokenizer/logit parity, matched ACF vs Transformer, and physical GPU profiling. Keep original 22GB GPU, 256GB RAM, 2TB NVMe, 15–30 tok/s objective explicit.


## RESEARCH EVIDENCE UPDATE — GATE 12 (2026-12-23)
A local Python stdlib **NDS v0.1 transactional content-addressed store** passed 16/16 unit tests, and 16/16 again after clean ZIP re-extraction. Code, tests and README: `research/gate12/`. The store uses immutable SHA-256 blobs and an fsync+atomic-rename JSON manifest, with multi-object publication, deduplication, stale-generation rejection in a single-writer model, and corruption checks. It is **not a native filesystem**, not safe for concurrent writers or untrusted symlink trees, and physical power-loss durability is unproven. Next: integrate Gate11 Neural IR artifacts into NDS, transactional snapshots/GC and fault injection, while prioritizing a real pretrained-model import and autoregressive ACF comparison. No measured GPU performance or large-model intelligence parity. The target remains 22GB VRAM, 256GB RAM, 2TB NVMe and 15–30 tok/s on specified workloads.


## RESEARCH EVIDENCE UPDATE — GATE 13 (2026-12-23)
Neural IR + NDS integration now publishes a trained TinyGPT graph and weights as **30 logical objects in one NDS manifest generation**, restores them and runs CPU inference. Local tests: **12/12 passed**. PyTorch vs restored NumPy Neural IR maximum absolute logit difference **5.960464477539062e-7**, identical argmax token predictions. Five warm local filesystem restores averaged **11.7675 ms**; this is not physical cold NVMe or GPU transfer timing. Source and evidence: `research/gate13/`. Important remaining risks: restoration materializes temporary files; current NDS is single-writer, not native FS, and restore's per-key reads do not pin a generation against concurrent writers. Next priority is actual licensed pretrained model import with tokenizer/logit parity and native autoregressive ACF comparison on real text, rather than further synthetic-only optimization. Primary goal remains 22GB GPU, 256GB RAM, 2TB NVMe and unverified 15–30 tok/s / 400GB-artifact-quality targets.


## RESEARCH EVIDENCE UPDATE — GATE 14 (2026-12-23)
Native autoregressive ACF was compared with a dense causal reference in a CPU-only character prediction experiment on **repeated original English prose**. Seven local tests passed. Three seeds × 120 steps: dense 11,517 parameters, mean accuracy 31.662%, cross entropy 2.09747, batch8 latency 0.38983ms; task-routed ACF 15,905 parameters, mean accuracy 31.749%, cross entropy 2.14237, batch8 latency 0.55262ms. **No convincing ACF advantage**; ACF is slower and has worse loss. Major flaws: train and validation share repeated sentences, and parameters/compute are unmatched. Source and summary: `research/gate14/`. This is not a real pretrained-model import or GPU performance test. Next scientific priority: truly disjoint text, matched compute/parameters, proper language metrics and actual licensed pretrained import with tokenizer/logit parity. Keep primary 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tok/s / >400GB-artifact-quality objectives unverified.


## RESEARCH EVIDENCE UPDATE — GATE 15 (2026-12-23)
A local standard-library prototype implemented versioned, deterministic lexical fact retrieval with abstention. **12/12 unit tests passed**. 150 synthetic device-code records were initially absent; after adding them, exact-question accuracy on those 150 changed from 0% to 100%, with zero weight updates **because there is no neural model in this prototype**. 50/50 nonexistent device queries abstained. This is a tautological retrieval/insertion correctness check, not an intelligence or language-generalization result. GitHub code and evidence: `research/gate15/`. Next priorities: genuine disjoint-document paraphrase evaluation using the same frozen pretrained LLM (closed-book vs retrieved vs oracle context), adversarial false retrieval and prompt-injection testing, real licensed model/tokenizer/logit parity, and compute-matched native ACF. Avoid diverting from original 22GB GPU / 256GB RAM / 2TB NVMe and unverified 15–30 tok/s / 400GB-artifact-quality objective.


## RESEARCH EVIDENCE UPDATE — GATE 16 (2026-12-23)
A local deterministic retrieval benchmark passed 14/14 Python tests. On 120 synthetic held-out device facts initially absent from the index: closed-book 0% correct, retrieval 0%, oracle context 100%, and retrieval after inserting the exact facts 100%; unknown identifiers were rejected. See `research/gate16/`. This experiment **contains no neural model**; the oracle and post-insertion outcomes are true by construction. It proves neither language understanding nor retrieval-augmented LLM gains. Stop relying on synthetic exact-match benchmarks as evidence for the original intelligence objective. Prioritize a genuinely pretrained, licensed open model with tokenizer/logit parity, independent natural-language evaluation with frozen-model retrieval, and compute-matched ACF vs Transformer on disjoint texts. The 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tok/s / 400GB-artifact-quality targets remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 17 (2026-12-23)
Built a reusable four-mode retrieval evaluation harness (closed-book, lexical retrieved, oracle context, distractor) reporting exact-match, abstention, source correctness and latency. Local standard-library tests **14/14 passed after fixing a decimal-answer regex bug**. Four handcrafted synthetic examples with a deterministic non-neural extractor yield 0%/100%/100%/0% respectively. These are engineering smoke tests and **do not involve a pretrained LLM**. Source and summary: `research/gate17/`. Prioritize real licensed pretrained-model import with tokenizer/logit parity, independent document QA without explicit answer markers, compute-matched native ACF, and real GPU/RAM/NVMe profiling. Original 22GB VRAM/256GB RAM/2TB NVMe and 15–30 tok/s/large-model-quality targets remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 18 (2026-12-23)
Built a read-only local Hugging Face model preflight with config/tokenizer/Safetensors presence checks, SHA-256 inventory, symlink rejection and pickle .bin/.pt rejection. **10/10 local stdlib tests passed**. An optional same-framework PyTorch/Transformers double-load logits comparison is implemented but has **not been run against real pretrained weights** and does **not** establish independent Neural IR parity. Source: `research/gate18/`. Preflight checks only presence of Safetensors files, not their complete binary validity; license and provenance require separate verification. No pretrained model was downloaded or imported. This remains a blocking scientific milestone. Next: acquire vetted permissively licensed small pretrained model, record hashes/license, verify tokenizer and logits, implement an independent IR executor, then evaluate on disjoint language data and physical GPU. No claim of 15–30 tok/s or 400GB-artifact model quality.


## RESEARCH EVIDENCE UPDATE — GATE 19 (2026-12-23)
Gate19 closes a concrete Gate18 security gap: Safetensors filename presence alone does not establish valid model tensors. A local offline preflight now parses tensor contents using Safetensors, validates all tensors and optional shard index assignments, computes SHA-256 per shard and checks optional expected hashes, and rejects unsafe serialized formats, code files, symlinks, invalid shard paths and corrupt/missing weights. **14/14 local unit tests passed** using synthetic tensors. GitHub: `research/gate19/`. No real pretrained model has been downloaded or imported, and no independent Neural IR tokenizer/logit parity or GPU benchmark has been run. This remains a blocking acceptance gate; prioritize a pinned permissively licensed pretrained model with verified provenance and weights rather than more synthetic benchmarks. Original target: 22GB VRAM, 256GB RAM, 2TB NVMe, 15–30 tok/s and task-specific large-model quality, all unverified.


## RESEARCH EVIDENCE UPDATE — GATE 20 (2026-12-23)
The actual pretrained-model import remains BLOCKED: no real pretrained Safetensors/GGUF weights were found in the accessible research directory and the Hugging Face host failed DNS resolution from the container. A fail-closed offline acceptance/evidence checker was developed; 13/13 local stdlib tests passed for the isolated version. Source and acceptance scenarios published in `research/gate20/`. It validates evidence schema and weight hashes but **intentionally cannot accept a model based only on self-reported license, provenance or logit parity**. GitHub CI execution has not been independently confirmed. Do not mark the real-model import as completed. Next required step: acquire pinned, verified-license pretrained weights and tokenizer through an authorized route, validate with Gate19, independently reproduce tokenization/logits/generation, then compare native ACF on disjoint language tasks and benchmark physical CPU/GPU/RAM/NVMe. Original 22GB GPU, 256GB RAM, 2TB NVMe and 15–30 tok/s / 400GB-artifact-quality targets remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 21 (2026-12-23)
Independent audit of Gate14 revealed TWO methodological bugs: hard `argmax` expert selection had no differentiable path to router weights, so the router did not learn; and task routing over `mean(sequence)` leaked future tokens into earlier autoregressive predictions. Gate21 fixes both with first-token-only causal task routing and differentiable top-2 softmax expert gates. Local CPU tests: 5/5 passed, including nonzero router gradients, actual weight updates, and causal prefix invariance. Three-seed/120-step rerun on repeated toy text: dense accuracy 31.6623%, loss 2.097474, latency batch8 0.44765ms; repaired ACF accuracy 31.6406%, loss 2.144224, latency 0.779857ms. **Negative result**: ACF still worse in loss and latency. This is not a matched-compute or independent language generalization study. Source: `research/gate21/`. Previous Gate14 claims of trainable expert routing should be treated as invalid. Prioritize a real licensed pretrained model, disjoint text and matched FLOPs before architectural superiority claims. Original 22GB VRAM/256GB RAM/2TB NVMe and 15–30 tok/s goals remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 22 (2026-12-23)
A local CPU benchmark compared causal differentiable top-2 ACF with dense Transformer-style control using ten original training documents and four **distinct held-out documents**. Parameter counts are matched within 0.15% (ACF 22,340; dense 22,372); active FLOPs/training compute are NOT matched. Seven unit tests passed, including router gradient, causal prefix invariance and disjoint-document check. Three seeds × 160 steps: dense mean held-out next-character accuracy 23.2205%, loss 2.584373, batch8 latency 0.410663ms; ACF accuracy 21.4193%, loss 2.608652, latency 0.591818ms. **Negative result: ACF worse in quality and latency**. Tiny corpus, very short training and no confidence intervals limit conclusions. Source and summary: `research/gate22/`. Next priorities: genuine pretrained licensed model import and tokenizer/logit parity, compute-matched active FLOPs and training tokens, more disjoint language data, physical RTX 2080 Ti/RAM/NVMe measurement. The 15–30 tok/s and 400GB-artifact-quality objectives remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 23 (2026-12-23)
A paired-seed audit of **original Gate22 per-seed raw results** passed 10/10 local tests and is committed with reproducible data in `research/gate23/`. ACF-minus-dense mean deltas: held-out accuracy -1.8012 percentage points; cross-entropy +0.02428; CPU training time +0.1678s; batch8 latency +0.1812ms. ACF had worse accuracy and latency in all three seeds, but **better loss in one seed**. Do not claim uniform loss disadvantage or statistical significance from 3 seeds. Parameter count was nearly matched, active FLOPs not matched, and held-out text comprises four sentences. Main blockers unchanged: no genuine licensed pretrained model imported with tokenizer/independent Neural IR parity; no RTX 2080 Ti/RAM/NVMe measurements; no 15–30 tok/s or large-model-quality evidence. Further toy ACF optimizations are lower priority than these acceptance gates.


## RESEARCH EVIDENCE UPDATE — GATE 24 (2026-12-24)
A local PyTorch 2.10.0+cpu operator-level forward audit reused the Gate22 architecture (batch 8, sequence 24, untrained weights). **6/6 tests passed**. Dense: 22,372 params, 6,998,016 profiler-reported FLOPs, 0.466291ms median; ACF: 22,340 params, 5,341,184 profiler-reported FLOPs, 0.663267ms median. ACF has 23.67% fewer **counted** FLOPs but 42.24% higher CPU latency. Torch profiler does not count all operators; no backward FLOPs or GPU timing. Hypothesized dispatch/indexing overhead needs direct profiling. Source and reproducible audit: `research/gate24/`. Do not infer RTX 2080 Ti throughput or general LLM quality. Actual licensed pretrained model import with tokenizer/logit parity and physical GPU/CPU/RAM/NVMe measurements remain primary blockers to the 15–30 tok/s and large-model-quality target.


## RESEARCH EVIDENCE UPDATE — GATE 25 (2026-12-24)
A reproducibility audit identified a real GitHub defect: Gate24's published profiler imported `best_dense_ff()` from Gate22's published experiment, where it did not exist. The local ZIP had a different reference module and masked this error. Fixed Gate24 in commit `436a716794d6d939f955c740ad6d4c5a7117f660`. Local reconstruction of the published module layout passed **10/10 tests** (6 original plus 4 dependency/regression tests). Rerun on CPU batch8×24: dense 6,998,016 profiler-counted FLOPs / 0.4673ms; ACF 5,341,184 FLOPs / 0.6545ms. Source and audit: `research/gate25/`. No GitHub Actions CI success is claimed. Crucial project rule: **every published benchmark must be runnable from GitHub source alone, without hidden local modules**. Primary research blockers still are actual licensed pretrained model import with tokenizer/logit parity, independent language evaluation, and physical 22GB GPU / 256GB RAM / 2TB NVMe profiling. The 15–30 tok/s / 400GB-artifact-quality targets remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 26 (2026-12-24)
A GitHub Actions regression workflow was committed as `.github/workflows/research-regression.yml`, covering Gates 12, 15, 16, 17, 19, 20, 21, 22, 23, 24 and 25. Local verification: 79/79 stdlib tests (Gates 12/15/16/17/20/23) and 10/10 Gate24/25 tests passed. **CRITICAL: first GitHub Actions run #51438707111 completed with FAILURE in both jobs.** Job steps were empty and logs returned 404 BlobNotFound, so the cause is unknown; no GitHub CI success can be claimed. Evidence: `research/gate26/`. Do not misrepresent CI as green. Check GitHub Actions runner/repository settings and obtain diagnostic logs before declaring CI accepted. Main scientific blockers remain real pretrained model import with independent tokenizer/logit parity, meaningful language benchmarks and physical 22GB GPU/256GB RAM/2TB NVMe profiling. The 15–30 tok/s / 400GB-artifact-quality objective is unverified.


## RESEARCH EVIDENCE UPDATE — GATE 27 (2026-12-24)
A substantive architecture bridge was committed at `research/gate27/`: an independent NumPy GPT-2 forward executor supporting HF-style GPT-2 Safetensors tensors, causal attention, layer norms, tanh-GELU, tied head, and token-ID greedy decoding. Eight regression tests were authored comparing its synthetic-weight logits against a separately implemented PyTorch reference, plus causal invariance, save/reload and validation cases. GitHub CI workflow now includes Gate27 tests. **Important: Gate27 tests have not yet been confirmed green in GitHub CI and no actual pretrained weights have been obtained or imported.** There is no tokenizer parity, real pretrained checkpoint logits comparison, natural-language quality benchmark, or physical GPU/CPU/RAM/NVMe measurement. Do not equate synthetic architecture parity with pretrained-model import. Repository GitHub Actions previously failed before logs/steps were available, so CI acceptance remains blocked. The main 15–30 tok/s / 400GB-artifact-quality goal remains unverified.


## RESEARCH EVIDENCE UPDATE — GATE 28 (2026-12-24)
A local reconstruction of the published Gate27 independent NumPy GPT-2 forward mathematics was compared against a separately implemented PyTorch reference on identical synthetic weights. **6/6 tests passed locally** (including causality, input validation and four random seeds); maximum absolute logit difference for the batch2×4, 2-layer, 4-head, 16-dimensional toy architecture was **7.017211028914616e-08**. Reproducible tests and results committed at `research/gate28/`; CI workflow includes Gate28. This is meaningful synthetic architecture-level numerical parity but **NOT real pretrained model import**. Clean GitHub checkout and GitHub Actions green status remain unverified; previous GitHub Actions jobs failed without accessible logs. There are no real licensed pretrained weights, tokenizer parity, language-quality evaluation, or physical GPU/CPU/RAM/NVMe measurements. The original 15–30 tok/s and 400GB-artifact-quality targets remain unverified. Prioritize a verified pretrained checkpoint and hardware benchmarks, not more synthetic benchmarks.


## RESEARCH EVIDENCE UPDATE — GATE 29 (2026-12-24)
An independent offline GPT-2 byte-level BPE tokenizer was implemented and locally tested: **11/11 tests passed**, including multilingual Unicode roundtrip, byte-to-unicode bijection, merge priority and file loading. Source, tests and summary: `research/gate29/`. CI workflow includes Gate29 and its `regex` dependency, but GitHub CI green status remains unverified. The tokenizer supports original GPT-2 `vocab.json` + `merges.txt` but **official GPT-2 tokenizer files and pretrained weights have not been obtained**, so reference token-ID parity and actual pretrained-model import remain unverified. Current environment cannot resolve huggingface.co via DNS. Prioritize a verified licensed real checkpoint, official tokenizer comparison, independent GPT-2 logit parity on real weights, then physical GPU/CPU/RAM/NVMe profiling. Do not equate synthetic tokenizer tests with production compatibility or 15–30 tok/s/large-model-quality evidence.


## RESEARCH EVIDENCE UPDATE — GATE 30 (2026-12-24)
An offline end-to-end text→GPT-2 byte-level BPE→independent NumPy GPT-2 logits→greedy token IDs→decoded text pipeline was committed under `research/gate30/`, reusing Gate27 and Gate29. **12/12 local integration tests passed** on a synthetic 1-layer, 8-hidden-dimensional checkpoint, including Unicode, determinism, context budget, logits shape and four-file SHA-256 integrity checks. An initial local integration copy lacked Gate27's published `load_model` function; restored that loader from the published implementation and reran successfully. Optional hash manifest verifies integrity only if a trusted expected manifest is supplied; hashes do not authenticate model provenance. GitHub CI green status not verified. **No genuine pretrained model has been acquired, imported or evaluated; no official tokenizer parity, language-quality evidence, physical GPU/CPU/RAM/NVMe measurement or NMOS boot.** The 15–30 tokens/sec and quality-of-large-model objectives remain unverified. Next mandatory gate is real licensed pinned checkpoint + official tokenizer + independent reference logit parity; stop treating additional synthetic tests as evidence of progress toward intelligence.


## RESEARCH EVIDENCE UPDATE — GATE 31 (2026-12-24)
NDS snapshot/recovery prototype implemented in `research/gate31/`, extending the existing Gate12 single-writer content-addressed store. Features: named immutable snapshot manifests, point-in-time reads, restore to a new manifest generation, SHA-256 blob verification, stale generation rejection and injected failures before publication. **12/12 unit tests passed locally** on a manually reconstructed copy of the published sources (0.068 s); CI workflow now includes Gate31, but GitHub CI green status remains unverified. Snapshot semantics depend on host filesystem rename/fsync and have not been tested under physical power loss; this is NOT a native Neural Machine filesystem. Multi-process writers, GC, encryption, quotas and physical NVMe performance remain open. No real licensed pretrained checkpoint imported, no independent real-model tokenizer/logit parity, no physical GPU/CPU/RAM/NVMe measurements. Do not substitute NDS incremental features for the main real-model acceptance gate. Original 15–30 tok/s / 400GB-artifact-quality objectives remain unverified.


## RESEARCH EVIDENCE UPDATE — GATE 32 (2026-12-24)
A local-checkpoint verification CLI and independently coded PyTorch GPT-2 reference were published in `research/gate32/`. Local tests **5/5 passed** on a synthetic 1-layer random-weight Gate30 fixture, comparing the published independent NumPy GPT-2 executor to PyTorch after byte-level BPE encoding of English, Russian/emoji and Japanese. Maximum absolute logit errors respectively 1.4405929046890087e-08, 1.3219905489747497e-08 and 1.361304315106171e-08. CLI records model weight and tokenizer file SHA-256 but those hashes are not authenticated against upstream provenance. CI workflow includes Gate32; GitHub CI green status remains unverified. Local DNS lookup failed for huggingface.co, github.com and raw.githubusercontent.com, and no real pretrained checkpoint was present. **No real pretrained weights imported; no official tokenizer/Transformers reference parity; no language-quality or RTX 2080 Ti/CPU/RAM/NVMe benchmark; no native NMOS.** These remain blocking criteria, and synthetic parity does not prove pretrained-model compatibility or the 15–30 tok/s / 400GB-artifact-quality objective.


## RESEARCH EVIDENCE UPDATE — GATE 33 (2026-12-24)
An explicitly bounded, non-destructive CPU/RAM/temporary-filesystem benchmark and 8 regression tests were published under `research/gate33/`. Actual measurements were executed separately in the assistant's Linux container (NumPy 2.3.5, torch 2.10.0+cpu, CUDA unavailable): 256×256 FP32 NumPy matrix multiply median estimated 102.5339 GFLOP/s (5 repetitions); 32MiB array copy median 10.7734 GiB/s (5); 8MiB temporary-file write+fsync median 1912.77 MiB/s and read median 315.08 MiB/s (3). These are **NOT** measurements on the user's RTX 2080 Ti/256GB RAM/2TB NVMe hardware. Reads may be cached; filesystem is not identified as physical NVMe; NumPy FLOPs are not LLM token throughput. Source and summary: `research/gate33/`; full local raw samples are available as conversation artifact, but only a summary was committed to GitHub. Published regression tests have NOT been independently confirmed green from a clean GitHub checkout. Public Hugging Face model card identifies `openai-community/gpt2` as MIT licensed and lists Safetensors checkpoint and tokenizer; direct download from container failed due DNS/network. No real pretrained checkpoint imported or benchmarked. Do not claim 15–30 tok/s, 400GB-artifact-quality, hybrid CPU/GPU speedup, or native NMOS. Prioritize a verified pinned real checkpoint and authorized physical GPU-host measurements.


## RESEARCH EVIDENCE UPDATE — GATE 34 (2026-12-24)
Implemented a bounded CUDA GPU probe at `research/gate34/` measuring pinned CPU RAM→GPU VRAM and reverse transfer using CUDA events, plus a small in-place GPU add. Input restricted to 1–64 MiB and 1–20 repetitions; no persistent files other than explicitly requested JSON, no production changes. **11/11 local tests passed** on the assistant's CPU-only environment; actual GPU result is `skipped: CUDA not available`, NOT a measured GPU bandwidth. CI workflow updated but GitHub CI green status not independently confirmed. IMPORTANT: the probe does not enforce the HMD GPU 68°C / 85% safety policy; it must not be run on busy production hardware without authorized thermal supervision. No real RTX 2080 Ti/PCIe/NVMe timings, concurrent CPU/GPU measurements, pretrained-model import or tokens/sec are established. Main original target 15–30 tok/s and task-specific large-model quality remains unverified. Next step: run bounded probe on authorized research host with temperature/power monitoring, then real licensed pretrained checkpoint import with tokenizer/logit parity.


## RESEARCH EVIDENCE UPDATE — GATE 35 (2026-12-24)
A fail-closed NVIDIA GPU safety supervisor was published under `research/gate35/` for the Gate34 benchmark. It checks nvidia-smi telemetry before launch and polls during the child benchmark (default 100 ms), aborting the child process group if temperature exceeds 68°C, GPU utilization exceeds 85%, telemetry fails or runtime expires. Caller cannot relax these limits. **14/14 local unit tests passed**, and actual CPU-only host preflight blocked with `sensor unavailable: FileNotFoundError` and exit code 2; no GPU work launched. This is a supervisory guard, NOT a hardware-enforced GPU utilization or temperature cap; brief excursions between samples are possible and shared GPU activity cannot be isolated. It must not be used as evidence of safe stress-testing without host policy enforcement. GitHub CI workflow updated; green status not independently confirmed. Still no physical RTX 2080 Ti/PCIe/NVMe measurements, real licensed pretrained checkpoint import, verified tokenization/logits, LLM throughput or native NMOS. The 15–30 tok/s / 400GB-artifact-quality goal remains unverified.


## RESEARCH EVIDENCE UPDATE — GATE 36 (2026-12-24)
Independent audit found a **false-positive GPU benchmark acceptance risk**: Gate35 previously treated Gate34 child exit code 0 as success even when Gate34 reported `status=skipped` / `gpu_measured=false` (CUDA unavailable). Gate35 CLI was patched to verify a Gate36 GPU-result contract before success; the contract requires `status=measured`, `gpu_measured=true`, GPU identity, finite positive H2D and D2H timings/bandwidth, rejecting missing/symlinked/oversized/invalid results. **10/10 local Python tests passed** (0.010s) and source/test/README/results committed in `research/gate36/`; CI workflow updated. No full end-to-end CUDA integration test or GitHub Actions green run has been confirmed. This is a result-consistency check, not hardware-enforced thermal/utilization control or authenticated telemetry. No real pretrained model imported, no RTX 2080 Ti/PCIe/NVMe measurements, no LLM token throughput. Preserve priorities: licensed pinned real checkpoint and tokenizer with trusted SHA-256, independent logit parity, then authorized physical GPU measurements. No production changes.


## RESEARCH EVIDENCE UPDATE — GATE 37 (2026-12-24)
Independent audit found a **stale-result acceptance risk** after Gate36: a pre-existing, valid-looking `status=measured` GPU JSON file could be reused when a subsequent benchmark child returned exit code 0 without producing fresh output. Gate35 CLI now refuses existing/symlinked output paths before launch and verifies the new output's modification timestamp is not older than the run start; it then applies Gate36 semantic checks. `research/gate37/` includes the source, nine unit tests and reproducibility instructions. **9/9 tests passed locally** (0.009s) on a reconstructed copy of the published sources. GitHub CI green status remains unverified. This prevents accidental stale-file reuse, not malicious concurrent tampering or telemetry forgery; Gate35 sensor polling is not a hardware-enforced 68°C / 85% limit. No physical GPU tests, pretrained model import, authenticated upstream SHA-256, token throughput, or native NMOS. Main original Neural Machine goals remain blocked; prioritize real licensed checkpoint and actual GPU-host measurements. Production untouched.


## RESEARCH EVIDENCE UPDATE — GATE 38 (2026-12-24)
Prioritized the original real-pretrained-model blocker instead of further synthetic experiments. Published `research/gate38/acquire_gpt2.py` and 9 mock-based contract tests for pinned `openai-community/gpt2` acquisition, checking full 40-character revision, resolved revision, Hugging Face model-card MIT tag, required tokenizer/config/weight files, upstream Git-LFS SHA-256 of model.safetensors, local downloaded SHA-256 and safe output-directory containment. CI workflow updated. **The 9 authored tests have not been independently executed from a clean GitHub checkout and GitHub CI green status is not confirmed.** Direct download of the model's config failed; container DNS for huggingface.co is unavailable. No real model weights or tokenizer were acquired; no actual trusted upstream commit/LFS SHA pinned, no independent official tokenizer/logit parity, no RTX 2080 Ti hardware benchmark. Upstream license metadata and LFS SHA are upstream assertions and do not replace independent legal review/provenance validation. Next: obtain authenticated pinned commit and weights in an authorized network-enabled environment, verify all files, compare with trusted Transformers reference, then run target-hardware measurements. No production changes.
