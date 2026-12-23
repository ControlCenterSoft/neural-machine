# Neural Machine Gate 13 — Neural IR + NDS Integration
Date: 2026-12-23. **12/12 locally executed tests passed**. An independently trained small TinyGPT is lowered into Gate10 typed Neural IR, exported via Gate11 portable JSON/NPY format, published in one Gate12 NDS generation, restored and executed with NumPy CPU.

## Measured result
- Published generation: **1**; logical objects: **30**.
- Max absolute logit difference against PyTorch reference: **5.960464477539062e-7**.
- Argmax token predictions: **identical**.
- Five consecutive restore timings on local warm filesystem (ms): 12.4853, 11.5268, 10.6900, 11.9129, 12.2224; mean **11.7675 ms**.
- These are local CPU/filesystem measurements, **not cold NVMe bandwidth, RAM→VRAM transfers or generated tokens/sec**.

## Reproduce from GitHub
From repository root, with NumPy, SciPy and PyTorch:
`PYTHONPATH=research/gate09:research/gate10:research/gate11:research/gate12:research/gate13 OPENBLAS_NUM_THREADS=1 python -m unittest -v research/gate13/test_gate13.py`
Source dependencies are committed in the corresponding Gate09–12 directories. A local isolated ZIP contains those dependencies alongside Gate13.

## Verified
- One-generation publication of 30 model objects; reopening storage.
- Restored graph yields exact same outputs as original IR graph, and near-equal logits to PyTorch.
- Duplicate content not rewritten; stale generation rejected.
- Corrupt blob rejected; missing model and unrelated/orphan object ignored.
- Simple repeated restore timing instrumented.

## Limitations
- **Not zero-copy**: uses temporary files to bridge the existing portable loader and NDS.
- NDS is not a native filesystem; its single-writer semantics are not multi-process safe.
- Restoring the model reads individual blobs, without pinned GPU buffers, NVMe I/O scheduling, or cache residency.
- TinyGPT was trained on synthetic modular arithmetic; not a natural-language or external pretrained model.
- No proof of original ACF superiority, 15–30 tok/s, 400+ GB model intelligence or native NMOS.

## Priority
Import an actual licensed pretrained language model with tokenizer/logit parity, train a native autoregressive ACF against a compute-matched Transformer on held-out text, and then measure physical GPU/CPU/RAM/NVMe transfers.
