# Neural Machine — Gate 07: Independent NumPy Executor
Date: 2026-12-23. **8/8 local CPU tests passed**. This implementation computes Gate06 TinyGPT logits using NumPy without PyTorch for inference. PyTorch is used only as the reference model in the tests. This is a fixed architecture executor, **not yet a general typed Neural IR**, CUDA runtime, native ACF or NMOS.

## Reproduce
Copy `research/gate06/model.py` alongside these files, then run `OPENBLAS_NUM_THREADS=1 python -m unittest -v test_gate07`. Requires NumPy and PyTorch for test reference. Standalone inference needs only NumPy and NMB exported weights.

## Results (random initialized weights, PyTorch CPU reference)
| Batch × tokens | Maximum absolute logit difference | Argmax token parity |
|---|---:|---|
| 1×1 | 1.4300e-7 | yes |
| 3×7 | 3.8528e-7 | yes |
| 2×32 | 4.3196e-7 | yes |
| 4×2 | 3.5558e-7 | yes |

## Boundaries
No pretrained weights, natural-language quality, GPU execution, training parity or speedup measured. Numerical parity is tested only for these configurations and one initialized model. The implementation uses NumPy matrix multiplication and a Python erf vectorizer, so performance may be poor. Import/export still uses Gate06 format. A truly general Neural IR needs a typed operation schema, independent executor, versioning, shape validation and more architectures.

## Next
Train TinyGPT and test parity on trained weights; import a small licensed pretrained model; implement typed IR and a reference graph interpreter; compare against optimized baselines; move to physical GPU after safe access is restored. Keep primary 22GB VRAM/256GB RAM/2TB NVMe and 15–30 tok/s goals distinct from these parity tests.
