# Neural Machine Gate 19 — Actual Safetensors Integrity Preflight
Date: 2026-12-23. **14/14 local Python tests passed** in isolated environment (NumPy and Safetensors). This replaces the Gate18 filename-only check with actual Safetensors decoding and tensor inventory, shard-index reconciliation, per-shard SHA-256, expected-hash comparison, and rejection of symlinks, Python code, pickle weights, missing config/tokenizer, malformed weights, invalid paths and missing shards.

Reproduce: `cd research/gate19 && python -m unittest -v test_preflight`.

**No real pretrained weights downloaded, imported or executed.** All unit-test weights are synthetically generated. License, pretrained provenance and independent Neural IR parity explicitly remain false in the returned report. This does not constitute a hardened hostile-checkpoint sandbox; there is no protection from concurrent filesystem mutation, decompression/resource exhaustion or malicious metadata beyond the listed checks. Use only a vetted, isolated, read-only model directory.

Next hard gate: obtain a pinned permissively licensed small pretrained model, record source/revision/license and SHA-256, verify tokenizer and logits against a genuinely independent Neural IR implementation, and test held-out natural language. The original 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tokens/sec target remains unverified.
