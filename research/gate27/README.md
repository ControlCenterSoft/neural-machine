# Gate 27 — Independent NumPy GPT-2 executor (architecture bridge)

**Purpose:** break the recurring dependency on a pretrained-model download by implementing a real GPT-2 architecture execution path that accepts standard Hugging Face GPT-2 Safetensors checkpoint tensors. This is a genuine *architecture adapter*, **not a completed import of pretrained weights**.

Files:
- `gpt2_numpy.py`: NumPy-only GPT-2 token/position embeddings, pre-LN causal self-attention, GPT-2 Conv1D layout, tanh-approx GELU, MLP, tied output projection, greedy token-id decoding and local Safetensors loader.
- `test_gpt2_numpy.py`: eight intended numerical and safety regression tests, including independently coded PyTorch reference logits, causal prefix invariance, save/reload and context limits.

**Limitations and acceptance:**
- No pretrained model was downloaded or evaluated; only synthetic initialized tensors are used in tests.
- A pretrained tokenizer is not included. Greedy generation returns token IDs, not text.
- Full real-checkpoint acceptance requires license/revision/hash, tokenization parity, numerical logits comparison against the same real checkpoint loaded in an established framework, and held-out language tests.
- Not a hardened hostile-checkpoint loader. Run Gate19 preflight and validate provenance before loading.
- GPU/CPU/RAM/NVMe hybrid scheduling is not implemented. 15–30 tokens/sec and quality of much larger models remain unverified.

Reproduce from repository checkout after installing NumPy, PyTorch and Safetensors:
`PYTHONPATH=research/gate27 python -m unittest -v research/gate27/test_gpt2_numpy.py`

**Test execution status:** the source and tests have been published; do not infer GitHub CI success while the repository Actions runners remain failing before producing logs.