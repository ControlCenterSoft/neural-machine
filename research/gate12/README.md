# Neural Machine Gate 12 — NDS transactional prototype
Date: 2026-12-23. **16/16 local Python stdlib tests passed**, and **16/16 passed after clean ZIP re-extraction**.

## Implemented
- Content-addressed immutable binary blobs using SHA-256.
- Atomic manifest replacement with os.replace after fsync of blob data and directories.
- Multiple logical object updates published as one manifest generation.
- Generation check for stale writes in a **single-writer** execution model.
- Restart/reopen, corruption detection, deduplication, and ignored orphan blobs.
- Strict logical object keys and deterministic JSON manifest encoding.

## Reproduce
`cd research/gate12 && python3 -m unittest -v test_nds`

## Explicit limits
- NOT a native disk filesystem: it uses the host filesystem's atomic rename/fsync semantics.
- NOT safe for concurrent multi-process writers; generation check is not a lock or CAS.
- NOT hardened for untrusted symlinks/hardlinks; no GC, encryption, quotas, native block layout or real power-loss tests.
- Crash consistency is designed but not proven against physical power failures.
- No physical GPU/CPU/RAM/NVMe performance measurements, and no LLM quality improvement.

## Next
Integrate Gate11 IR artifacts, snapshot reads, transactional GC and fault injection. In parallel prioritize real pretrained model import and autoregressive ACF comparison. Original target: 22 GB VRAM, 256 GB RAM, 2 TB NVMe; task-specific quality approaching >400 GB artifact models at 15–30 tokens/sec remains unproven.
