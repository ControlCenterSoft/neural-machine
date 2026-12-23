# Gate21 — Correcting two ACF validity defects

Verified locally: 5/5 PyTorch CPU tests passed. Gate14's hard argmax router received no learning gradient; its whole-sequence mean pooled future tokens and violated causality. Gate21 uses first-token task routing and differentiable top-2 softmax gates. Tests confirm nonzero router gradients, actual router weight updates and causal prefix invariance.

Three seeds, 120 training steps, original repeated-text toy data: dense 11,517 parameters, 31.6623% accuracy, loss 2.097474, batch8 latency 0.447650 ms; repaired ACF 15,905 parameters, 31.6406% accuracy, loss 2.144224, batch8 latency 0.779857 ms. ACF still loses on loss and latency. This is not a matched-parameter or matched-compute study; train and validation share repeated text, so results do not establish language generalization. No pretrained weights or GPU benchmarks.

Run: `OPENBLAS_NUM_THREADS=1 python -m unittest -v test_gate21`; `OPENBLAS_NUM_THREADS=1 python gate21.py > results.json`.

Original target remains 22GB GPU, 256GB RAM, 2TB NVMe, quality of much larger models at 15–30 tokens/sec: unverified.
