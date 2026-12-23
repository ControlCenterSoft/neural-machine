# Neural Machine Gate 18 — Local pretrained-model import preflight

2026-12-23: **10/10 local Python tests passed**. Read-only preflight checks local config, tokenizer, Safetensors presence, SHA-256 file inventory, and rejects symlinks and pickle-format .bin/.pt files. An optional PyTorch/Transformers function checks same-framework double-load logit consistency, but **is not independent Neural IR parity**.

**No real pretrained weights downloaded, imported, or executed.** License/provenance verification is a separate mandatory gate. No evidence yet for large-model quality, 15–30 tokens/sec, or physical GPU/CPU/RAM/NVMe scheduling.

Reproduce: `cd research/gate18 && python3 -m unittest -v test_bridge`. For an actual model, obtain verified permissively licensed local Safetensors weights and tokenizer; pin dependency versions, review the model license, and do not enable remote code. Next implement an independent Neural IR backend for that architecture and test tokenizer/logit parity on disjoint text.