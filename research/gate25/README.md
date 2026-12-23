# Neural Machine Gate25 — GitHub reproducibility repair

2026-12-24: Found a real dependency defect in published Gate24: profiler imported `best_dense_ff` from Gate22, but published Gate22 did not define it. Local standalone ZIP masked the defect. **Fixed the published Gate24 profiler** by defining that helper locally.

A local reconstruction of the published module layout passed 6/6 old and 4/4 new tests (**10/10**). GitHub Actions CI execution has not been confirmed. Recheck on PyTorch CPU, batch8×24: dense 22,372 parameters, 6,998,016 profiler-counted FLOPs, 0.4673ms; ACF 22,340 parameters, 5,341,184 FLOPs, 0.6545ms. The results preserve the earlier negative speed finding; CPU timings are noisy and not GPU forecasts.

From repository root: `PYTHONPATH=research/gate22:research/gate24 OPENBLAS_NUM_THREADS=1 python -m unittest -v research/gate24/test_profile.py research/gate25/test_repo_contract.py`. Profiler source: `research/gate24/profile_compute.py`.

**Not achieved:** real licensed pretrained model import, independent tokenizer/logit parity, RTX 2080 Ti benchmark, 15–30 tok/s or large-model-quality target. No production changes.