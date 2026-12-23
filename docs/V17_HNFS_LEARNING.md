# Neural Machine v1.7: HNFS + autonomous learning research

## Architecture
HNFS is proposed as an AI-aware object layer: content-addressed weights,
immutable snapshots, tensor placement hints, prefetch plans and crash-safe
checkpoints. The current Python implementation is a **host-side prototype**,
not a new disk filesystem, NMOS driver, DMA engine or RAM/VRAM allocator.

Learning is a separate staged pipeline:
1. Discover models or datasets online when available, otherwise consult local catalog.
2. Quarantine external artifacts; validate hashes, provenance, licenses and format.
3. Produce a reproducible dataset and teacher evaluation, not blind weight merging.
4. Train HNA candidate in an isolated environment with a fixed resource budget.
5. Evaluate against immutable benchmarks and regression tests.
6. Retain the candidate for independent review. **Never auto-deploy to production.**

The candidate gate in this release is deterministic policy code only. It
does not download, run, train or install models.

## Verification
`python3 -m unittest tests.test_storage_learning -v`

## Future NMOS integration
Implement a freestanding block interface, journal/transaction semantics,
checksums, recovery from interrupted writes, tensor placement and async
device fences. Compare against ext4/XFS-backed object stores before claiming
a performance benefit.

## Security
No secrets, local infrastructure identifiers or private training data in
this public repository. Treat downloaded model artifacts as untrusted.
No arbitrary execution of model-supplied code. Track licenses and source
consent. Prevent a learning agent from changing its own evaluation criteria.
