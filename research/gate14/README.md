# Neural Machine Gate 14 — First Native Autoregressive ACF
Date: 2026-12-23. **7/7 CPU tests passed**. Three seeds × 120 AdamW steps, character-level next-token prediction using six original English sentences repeated 25 times. This is a deliberately small, **leaky** toy experiment: held-out split shares the same repeated sentences. It does NOT measure language generalization or reasoning.

| Metric (mean, 3 seeds) | Dense control | Native ACF top-1 task expert |
|---|---:|---:|
| Parameters | 11,517 | 15,905 |
| Held-out next-character accuracy | 31.662% | 31.749% |
| Cross entropy (lower better) | **2.09747** | 2.14237 |
| Training time, CPU | **0.49878 s** | 0.61440 s |
| Median batch-8 latency, CPU | **0.38983 ms** | 0.55262 ms |

The ACF did not demonstrate a convincing advantage; its cross-entropy and latency were worse. The two models are **not parameter-matched or compute-matched**. No real pretrained open-weight model was imported; that remains an open gate.

## Reproduction
`cd research/gate14 && OPENBLAS_NUM_THREADS=1 python -m unittest -v test_gate14 && OPENBLAS_NUM_THREADS=1 python experiment.py --steps 120 --output results.json`
Requires PyTorch CPU. Source text is original, authored for this experiment.

## Critical next gate
Use genuinely disjoint natural-language documents, a fixed external tokenizer, a pretrained reference model with verified license and tokenizer/logit parity, matched parameters/FLOPs/training tokens, confidence intervals, and GPU memory traffic measurements. Do not equate small CPU timing or repeated-text accuracy with the 15–30 tok/s / 400GB-artifact-quality target on RTX 2080 Ti 22GB, RAM 256GB and NVMe 2TB.
