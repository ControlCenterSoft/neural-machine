# Neural Machine ACF 0.1
Trainable research reference with top-k sparse expert dispatch and learned associative memory. **Not an LLM; no GPU or large-model equivalence demonstrated.** The building blocks are known ML techniques. Novelty requires further research and ablation.

Run: `python -m unittest -v test_acf` in this directory (PyTorch required). Local isolated CPU run on 2026-12-23: 12 tests passed. This is not a hardware benchmark.

`DenseControl` is a shape-compatible reference but **not parameter-matched**. Do not claim quality or speed improvements until matched parameter count, data, training FLOPs, held-out tests and independent evaluation. Routing and memory overhead may dominate.

Next: train on a fixed synthetic compositional task; parameter/compute-matched Transformer; ablate router/memory; NDS-backed external memory; NMB importer and GPU measurements. Production systems untouched.
