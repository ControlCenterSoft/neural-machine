# Neural Machine Gate 11 — Portable Neural IR v1
Date: 2026-12-23. **8/8 CPU tests passed** in local isolated package, and passed again after ZIP extraction. No GPU or LLM quality tests.

## Delivered
- Versioned JSON manifest with typed graph ops, fixed shapes and named tensor references.
- Per-tensor FP32 NumPy arrays with SHA-256 integrity checks, no pickle.
- Load graph and execute a **trained TinyGPT** via NumPy/SciPy without PyTorch for inference.
- Reject unsupported versions, corrupt tensor files, missing graph dependencies and path traversal.
- Deterministic canonical JSON manifest and create-only export.
- Exact saved/restored graph outputs; logit parity within 1e-4 versus PyTorch reference.

## Reproduce from GitHub
From repository root, with NumPy, SciPy and PyTorch installed:
`PYTHONPATH=research/gate10:research/gate09:research/gate11 OPENBLAS_NUM_THREADS=1 python -m unittest -v research/gate11/test_gate11.py`
The test uses existing Gate09 and Gate10 modules. Standalone isolated archive includes these dependencies.

## What this does NOT prove
- This is NOT a native NDS disk filesystem; all files are stored on a conventional filesystem.
- This is NOT a general pretrained-model converter, a GPU backend, novel ACF, NMOS or quality parity with a 400GB model.
- Export is **not crash-atomic**; interruption can leave an incomplete directory.
- Untrusted file handling still needs stronger sandboxing, symlink defenses, resource limits and a formal schema.
- The serialized graph is currently fixed-shape TinyGPT only; GPU, KV cache, quantization and symbolic shapes are absent.

## Next gates
1. Add crash-consistent, transactional NDS manifest publication and adversarial input tests.
2. Import a real permissively licensed small pretrained model including tokenizer and logits.
3. Build trainable autoregressive ACF and compare against compute-matched Transformer on held-out text.
4. Measure physical GPU/CPU/RAM/NVMe transfers on authorized hardware.
5. Keep original objective: task-specific quality approaching >400GB model artifacts at 15–30 tok/s on RTX 2080 Ti 22GB, dual Xeon, 256GB RAM, 2TB NVMe.
