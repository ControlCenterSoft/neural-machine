# Gate 31 — NDS snapshots and checked restore

Extends the existing Gate12 host-filesystem NDS prototype with named immutable snapshot manifests, point-in-time reads, checked restore (new generation), per-blob SHA-256 verification, stale-generation rejection and deterministic fault-injection points before snapshot write / restore publication.

**Local verification:** 12/12 unit tests passed (0.068 s) using manually reconstructed copies of the published Gate12 and Gate31 sources. This is not a clean GitHub checkout; GitHub CI green status not confirmed.

Reproduce: `PYTHONPATH=research/gate12:research/gate31 python -m unittest -v research/gate31/test_snapshots.py`.

**Important limits:** This is NOT a native filesystem or a physically proven power-loss-safe implementation. Single-writer only, no multi-process locking; no transactional GC, quota, encryption, or secure protection against concurrent adversarial file mutation. Snapshot creation uses an existence check then atomic replace and is not multi-writer safe. `restore` retains blobs and can orphan unreferenced blobs; never delete blob files without a snapshot-aware mark-and-sweep design. No measured NVMe throughput. Main project blockers remain licensed real pretrained model import, independent tokenizer/logit parity and physical GPU/CPU/RAM/NVMe profiling.