# Neural Object Fabric (NOF) — path-free storage design

## Decision
The target NMOS does **not** expose POSIX files, directories or path-based
model storage. Neural objects are referenced by opaque handles, versions and
typed graph edges. HNA, HCCP, the learning system and the NMOS runtime share
the same logical object namespace.

## Object types
Parameter, activation, context, knowledge, training and checkpoint.

## Memory tiers
RAM, VRAM and NVMe are physical placement targets, not namespaces.
A stable object identity is independent of its tier. A versioned handle
prevents stale writes. Scheduling must use dependency edges and explicit
device completion fences.

## Prototype boundary
`neural_storage/object_fabric.py` is an in-memory Python reference model.
It exposes no file paths. Relocation changes **metadata only** and does not
move bytes across devices. Its checkpoint serializes content but is not
durable and does not survive process termination. It is not concurrency-safe.
It is not a storage driver, operating system, or production-ready object store.

## Required kernel architecture
1. Object ID allocator and typed graph index.
2. Versioned immutable segments and copy-on-write updates.
3. NVMe block allocator, checksums and crash-consistent commit log.
4. Recovery with fault injection, power-loss tests and garbage collection.
5. RAM/VRAM residency, DMA transfers and GPU/CPU fence-aware access.
6. Content-addressed deduplication for immutable model tensors.
7. Tiering and prefetch driven by measured access traces.
8. Quotas, isolation and capabilities for autonomous learning.
9. Benchmark against conventional object stores before claiming speedups.

The final OS need not expose files or directories, but hardware still
requires blocks, persistence, addressing and recovery mechanisms.
