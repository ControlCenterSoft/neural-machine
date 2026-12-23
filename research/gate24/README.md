# Gate 24 — CPU operator audit: fewer counted FLOPs, slower ACF

**Executed 2026-12-24, local PyTorch 2.10.0+cpu, 6/6 tests passed.** Reuses the original Gate22 architecture; batch 8, sequence 24, untrained fixed-seed weights. Dense: 22,372 parameters, 6,998,016 profiler-counted FLOPs, 0.466291 ms median. ACF: 22,340 parameters, 5,341,184 profiler-counted FLOPs, 0.663267 ms median. ACF uses **23.67% fewer counted FLOPs but is 42.24% slower** in this small CPU experiment. This is compatible with routing/indexing/dispatch overhead but does not isolate a causal explanation.

**Important:** `torch.profiler(with_flops=True)` does not count every operator. This is NOT a full FLOP budget, backward training FLOPs, GPU timing, energy measurement, pretrained model import or proof of large-model intelligence. Results vary with CPU and PyTorch environment.

Reproduce from repository root: `PYTHONPATH=research/gate22:research/gate24 OPENBLAS_NUM_THREADS=1 python -m unittest -v research/gate24/test_profile.py` and `PYTHONPATH=research/gate22:research/gate24 OPENBLAS_NUM_THREADS=1 python research/gate24/profile_compute.py --out results.json`.

**Next engineering action:** batch expert dispatch, compare against a fused dense/selected-expert implementation, profile dispatch and memory movement separately; more importantly obtain a pinned licensed pretrained model with tokenizer/logit parity and benchmark physical RTX 2080 Ti 22GB, RAM 256GB, NVMe 2TB. Original 15–30 tok/s / 400GB-artifact-quality targets remain unverified.