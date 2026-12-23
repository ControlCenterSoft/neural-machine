# Neural Machine Gate23 — paired-seed audit of Gate22

Date: 2026-12-23. 10/10 local tests passed. Original six per-seed records are committed as `gate22_raw_results.json`. Run `python -m unittest -v test_audit` then `python audit.py --input gate22_raw_results.json --output results.json`.

**Measured paired ACF-minus-dense mean deltas:** held-out accuracy -0.018012 (−1.80 percentage points), held-out loss +0.024278, training time +0.167795 seconds, batch8 latency +0.181155 ms. ACF was less accurate and slower in all three seeds, but had lower loss in one seed. Three seeds and four held-out sentences are inadequate for broad statistical inference. Parameter count is nearly matched; active FLOPs are not. CPU timing is not GPU performance. This audit is not a new pretrained-model import.

**Decision:** do not expand synthetic routing experiments as primary work. Import pinned, licensed pretrained weights with tokenizer and independent Neural IR parity, then run realistic language benchmarks and physical CPU/GPU/RAM/NVMe profiling. Main 15–30 tok/s / 400GB-artifact-quality objective remains unverified.
