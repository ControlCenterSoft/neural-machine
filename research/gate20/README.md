# Neural Machine Gate20 — fail-closed pretrained model acceptance

2026-12-23: 13/13 local stdlib tests passed for the isolated Gate20 prototype. The public GitHub version provides the same 13 acceptance scenarios; CI execution on GitHub has not been independently confirmed.

**Blocker:** no real pretrained model weights available in research environment; Hugging Face host DNS lookup failed. Therefore **real model import, tokenizer parity, independent Neural IR logits and generation are NOT achieved**.

The offline checker verifies declared evidence shape, SHA-256 file hashes, no traversal/symlinks, required parity fields and finite logit tolerances. It intentionally never reports acceptance because provenance/license and independently reproduced logit artifacts require separate verification. The JSON self-assertions alone do not prove pretrained provenance or parity. This is not a model loader.

Run: `cd research/gate20 && python3 -m unittest -v test_acceptance`.

Next: acquire pinned, licensed pretrained model on an authorized network route, document revision and license, validate actual Safetensors via Gate19, verify tokenizer and logits with a genuinely independent Neural IR runtime, and run independent language tasks. No production changes. Hardware 22GB VRAM/256GB RAM/2TB NVMe and 15–30 tok/s remain unverified.