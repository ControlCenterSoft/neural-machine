# Neural Machine ACF 0.2 — controlled CPU experiment

First trained comparison of sparse ACF and similarly sized dense neural network. **Negative result**: dense control is better in this synthetic classification test. This is not a Transformer baseline, not a language model and not proof of general superiority or inferiority.

## Reproduction
From this directory with PyTorch CPU installed: `python -m unittest -v test_experiment` and `python experiment.py --steps 120 --out results.json`.

## Setup
- 1,024 training examples and 512 held-out synthetic examples, four nonlinear classes.
- 120 optimizer steps, batch 64, AdamW 0.004, 3 seeds.
- ACF: 10,280 parameters, 4 experts, top-2, learned memory; dense control: 10,234 parameters (width 66).
- Training data and validation data generated using separate deterministic seeds.
- CPU single torch thread, no GPU. Reported latencies are noisy short CPU timings.

## Observed averages (3 runs)
| Metric | ACF | Dense control |
|---|---:|---:|
| Accuracy | 72.33% | 76.11% |
| Validation loss | 0.7406 | 0.6489 |
| Training seconds | 0.3765 | 0.1329 |
| Batch32 median inference ms | 0.3614 | 0.0607 |

**Limitations:** same step count and similar parameter count, but not equal training FLOPs or optimization budget; dense control is not a Transformer. No statistical confidence with only 3 runs. Expert routing overhead is large at this scale. This is a deliberately small falsification gate.

## Next
Improve dispatch without Python loops, ablate memory, test task-level routing, compare matched training compute and a small actual Transformer; use physical GPU before performance claims. Continue NMB importer and NMOS/NDS designs in parallel.
