# Neural Machine ACF 0.4 — negative result on learned hybrid routing
Date: 2026-12-23. 12/12 CPU unit tests passed. 24 training runs: 4 modes × 2 synthetic task regimes × 3 seeds, 80 AdamW steps, 256 train / 128 held-out sequences, length 12, 11,369 parameters per model. NOT a language model, Transformer comparison or GPU benchmark.

| Model | Stationary accuracy | Mid-sequence switching accuracy | Stationary batch8 median latency (ms) | Switching batch8 median latency (ms) |
|---|---:|---:|---:|---:|
| Task-level | 68.62% | 45.23% | 0.303 | 0.434 |
| Token-level | 66.28% | 45.10% | 0.616 | 0.489 |
| Learned hybrid | 66.69% | 45.23% | 0.712 | 0.652 |
| Dense all-expert | **68.90%** | **45.57%** | **0.236** | **0.254** |

## Honest interpretation
- Dense control won on both accuracy and latency in this small CPU experiment. Parameter count matched, but active FLOPs did not.
- Task-level routing is faster than token-level in the stationary regime; however, reference executor still dispatches token rows. **No actual RAM/VRAM/NVMe expert loading was tested.**
- Learned interpolation of task and token gates added overhead without improving accuracy. It is not a new foundational AI operator.
- Switching-regime results are poor for all models, and 3 seeds are insufficient for broad generalization.
- No physical GPU benchmark or LLM quality test; 15–30 tokens/s and >400GB model equivalence remain unverified aspirations.

## Next mandatory gates
1. Implement genuine task-resident expert selection and count bytes transferred per task and per token.
2. Run a small autoregressive language-model experiment with a tuned parameter- and compute-matched Transformer.
3. Build Neural Model Bridge importer with token/logit parity.
4. Benchmark physical CPU/GPU/RAM/NVMe; quantify NUMA and cold/warm cache effects.
5. Keep Neural Data Storage and Neural Machine OS designs in parallel without claiming native filesystem or OS completion.

## Reproducibility
Local isolated experiment archive: neural_machine_acf_0_4.zip. The source and raw JSON results must be committed separately before GitHub-only reproducibility can be claimed. Python 3 + PyTorch CPU; run `python -m unittest -v test_model` and `python experiment.py --steps 80 --out results.json`. No production infrastructure changes.
