# Neural Dataflow integrity gate — 2026-12-23

## Changes
- period_dataflow now carries a NOF integrity registry.
- Every output object receives a checksum record.
- Dependencies are verified before being consumed.
- Cross-tier transfers use ni_move_checked rather than raw nb_move.
- Output reads reject corrupted data.
- The NMOS Makefile links nof_integrity.c for freestanding kernel builds.

## Verified on mgm
- Host dataflow test PASS, including intentionally corrupted dependency.
- Exact NMOS kernel dataflow routine host test PASS.
- Freestanding GCC -m32 compilation PASS.

## Important limits
- FNV-1a is a non-cryptographic checksum.
- The raw nb_move API can still bypass integrity; the trusted device
  backend must enforce validation at its lowest boundary.
- GPU is emulated in host RAM. No real GPU, DMA or device completion fence.
- No crash-consistent persistent object storage, no confirmed QEMU boot.
- A failed output registration after allocation can consume a slot; the
  future allocator must provide transactional rollback.
- The implementation is not thread-safe.

## Next acceptance gates
1. Validate complete integrated NMOS ELF and boot it in QEMU.
2. Add transactional output allocation and version publication.
3. Replace software completion tokens with trusted device fences.
4. Implement physical tensor storage and independent CPU/GPU queues.
5. Benchmark data transfer overhead and model quality on real hardware.
