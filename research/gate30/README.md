# Gate 30 — end-to-end offline GPT-2 checkpoint pipeline

Integrates the existing **Gate27 independent NumPy GPT-2 forward** and **Gate29 byte-level BPE tokenizer** into a runnable local text→token IDs→logits→greedy token IDs→text pipeline. Four-file SHA-256 manifest covers model weights, configuration, vocabulary and BPE merges. The manifest must come from a trusted source; hashes alone do not authenticate provenance.

Tests create a syntactically valid but **randomly initialized 1-layer GPT-2-like checkpoint**, not a pretrained model. They exercise Unicode roundtrip, logits shapes, greedy decoding, deterministic output, manifest tampering, malformed inputs and context limits. The checkpoint is deliberately tiny and its generated text is meaningless.

Reproduce:
`PYTHONPATH=research/gate27:research/gate29:research/gate30 python -m unittest -v research/gate30/test_runtime.py`
Dependencies: numpy, safetensors, regex. No transformers or torch required at runtime (the unit-test fixture uses NumPy).

**Acceptance blockers:** Real pinned licensed pretrained checkpoint and official tokenizer are still unavailable; no reference token-ID parity on official vocabulary, no real checkpoint logit parity, no language quality evidence, no GPU/CPU/RAM/NVMe measurements. Do not equate this end-to-end integration with a real pretrained-model import or independent OS. The original 15–30 tok/s and large-model-quality target remains unverified.