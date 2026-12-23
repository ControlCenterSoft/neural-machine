# Neural Machine Gate 06 — Autoregressive Reference + Neural Model Bridge
Date: 2026-12-23. **Verified CPU-only**. This is a tiny Transformer reference, NOT the native ACF, production LLM, physical GPU benchmark or existing-model converter.

Implemented a 28,544-parameter causal Transformer with masked multi-head attention, two blocks, positional embeddings, greedy generation and a strict JSON-manifest + NPZ FP32 tensor export/import prototype. Local isolated PyTorch 2.10.0+cpu tests: **12 passed, 0 failed**.

100 training steps on deterministic modular arithmetic sequences; held-out next-token accuracy **88.73698%**, cross entropy **0.441496**. After export/import, max absolute logit difference **0.0**, token predictions identical, generated sequences identical. These results establish parity only when both sides use the same PyTorch execution semantics. They do NOT demonstrate independent Neural IR execution, natural-language quality, GPU speed or a novel architecture.

Reproducible local archive includes model.py, experiment.py, test_gate06.py, results.json. For standalone reproduction run `python -m unittest -v test_gate06` and `python experiment.py --steps 100 --output results.json`. GitHub publication of source code is tracked separately; this document alone is not a runnable experiment.

**Next gates:** independent Neural IR executor; import a permissively licensed external small model with tokenizer/logit parity; autoregressive ACF with compute-matched Transformer; actual 22GB GPU + 256GB RAM measurements; NDS/NMOS design. Keep 15–30 tokens/s and >400GB model quality as unproven research targets. Never modify production models or infrastructure for these tests.
