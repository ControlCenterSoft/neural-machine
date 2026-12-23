# Neural Machine Gate28 — Independently verified GPT-2 math

2026-12-24: Reconstructed the published Gate27 NumPy GPT-2 forward algorithm locally and ran a separately implemented PyTorch reference on identical synthetic weights. **6/6 tests passed locally**. For 2 layers, 4 attention heads, 16-dimensional hidden state, 31-token vocabulary, batch 2 × sequence 4, **max absolute logit difference = 7.017211028914616e-08**. Also passed causal prefix invariance, context-length and invalid-token/head rejection, plus four weight seeds. Environment: local CPU, PyTorch and NumPy.

Reproduce from repository checkout:
`PYTHONPATH=research/gate27:research/gate28 python -m unittest -v research/gate28/test_parity.py`

This test source was committed to GitHub. It imports the **published Gate27** independent executor; the local reconstruction used for the verified run had the same forward mathematics, but a full clean-checkout rerun from GitHub is still required. GitHub Actions currently has a separate infrastructure failure and must not be reported green.

**Not completed:** acquisition of real pretrained model weights and license, real tokenizer parity, independent GPT-2 logits on real checkpoint, language generation evaluation, physical GPU/CPU/RAM/NVMe benchmark. No production infrastructure changed. Do not equate synthetic parity with actual pretrained import.