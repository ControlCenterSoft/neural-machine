# Neural Machine ACF 0.3 — Task-Level Routing Experiment

## Scope
A controlled CPU-only synthetic sequence classification experiment comparing **task-level expert selection** (once per sequence) against **token-level selection** (once per element). Both models have 10,280 trainable parameters, 4 experts, top-2 selection, and the same learned memory. This is not a language model and does not use GPU or NVMe.

## Observed results
3 seeds, 120 AdamW steps, 256 training sequences, 128 held-out sequences, length 12, 4 synthetic classes, single PyTorch CPU thread.

| Metric | Task routing | Token routing |
|---|---:|---:|
| Held-out accuracy (mean) | 72.05% | 68.23% |
| Batch8 median inference latency (mean, ms) | 0.495 | 0.562 |
| Training time (mean, seconds) | 0.521 | 0.617 |
| Routing decisions per batch of 8 × 12 | 8 | 96 |
| Expert assignments per batch | 16 | 192 |

**Interpretation:** on this one task, task-level routing is more accurate and faster. Counts of routing decisions/assignments are algorithmic counts, not measurements of disk or PCIe transfers. There is no demonstrated gain against a matched dense Transformer. Small timings are noisy. Neither model includes physical expert offloading.

## Reproduction
With PyTorch installed: `python -m unittest -v test_task_routing`; `python benchmark.py --steps 120 --output results.json`.

## Next
Compare against a parameter/compute-matched dense control and small Transformer, multiple task distributions and longer sequences; measure expert churn and true CPU/GPU/NVMe transfers; train a text autoregressive prototype; pursue exact-import NMB. Track independent quality metrics.
