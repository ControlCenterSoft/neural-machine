# Neural Machine Gate 10 — full trained TinyGPT via typed Neural IR
Date: 2026-12-23. **8/8 local CPU unit tests passed** after fixing an invalid long-sequence test input. The first run failed 1/8 because the test supplied only 12 tokens while requesting 32; the corrected test generates a valid 32-token input.

## Delivered
- Typed fixed-shape ordered DAG with explicit FP32/int64 input specs, dependency validation and intermediate shape checks.
- Full TinyGPT lowering into embedding, add, affine layer normalization, fused causal attention, linear and GELU operations.
- PyTorch-trained weights consumed by NumPy CPU execution; token argmax parity on batch/sequence configurations 1×1, 3×7, 2×12, 1×32.
- 8 automated tests including negative validation cases.

## Reproduce
From repository root, with NumPy, SciPy and PyTorch installed:
`OPENBLAS_NUM_THREADS=1 python -m unittest -v research/gate10/test_gate10.py`
This test imports `research/gate09/gate09.py` as its reference. The local test archive has the same dependency in a sibling folder. **Do not claim standalone operation without that reference test file.**

## Limitations
This is a fixed TinyGPT lowering and typed interpreter, not a fully general IR compiler. Attention is a fused op; no symbolic shapes, serialization, GPU backend, quantization, KV cache, external pretrained weights or independent tokenizer. CPU inference still uses NumPy and SciPy; no throughput advantage or novel ACF intelligence has been demonstrated. 15–30 tok/s and quality parity with >400GB model artifacts remain unverified.

## Next
1. Add portable versioned IR serialization and full validation.
2. Import a real small licensed pretrained model with tokenizer/logit parity.
3. Build an autoregressive native ACF model and matched Transformer quality comparison.
4. Implement physical CPU/GPU data placement only after actual GPU access and benchmarks.
5. Keep NDS and NMOS research aligned with 22GB VRAM, 256GB RAM, 2TB NVMe.
