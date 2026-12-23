# Neural Machine — Gate 29: independent GPT-2 byte-level BPE tokenizer

2026-12-24: **11/11 local tests passed** on the standalone implementation, covering byte mapping, English/Russian/Japanese/emoji roundtrips, whitespace, BPE merge rank, file loading and invalid inputs. Published implementation uses the same algorithm.

This provides an offline tokenizer for GPT-2's original `vocab.json` and `merges.txt` formats. It does **not** download a real vocabulary or pretrained weights, and does **not** yet prove parity with a reference tokenizer on the actual GPT-2 vocabulary. Dependency: Python `regex` (not stdlib).

Reproduce: `PYTHONPATH=research/gate29 python -m unittest -v research/gate29/test_tokenizer.py`.

**Main scientific acceptance remains blocked:** obtain pinned, licensed pretrained GPT-2 weights and official tokenizer files, hash them, compare exact token IDs and independent NumPy-vs-reference logits, measure held-out language generation, then benchmark actual RTX 2080 Ti/CPU/RAM/NVMe. No production changes. The 15–30 tokens/sec and quality of much larger models remain unverified.