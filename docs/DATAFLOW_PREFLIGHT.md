# Neural Dataflow preflight — 2026-12-23

Before any input relocation, the executor now:
1. Checks NOF object and integrity registry capacity.
2. Checks graph eligibility.
3. Verifies all input object checksums.
4. Reads and validates the arithmetic result, including overflow.

Verified on mgm:
- Normal byte-backed CPU/GPU-labelled dataflow PASS.
- Corrupted input rejected PASS.
- Exhausted output capacity rejected without relocating dependency PASS.
- Overflow rejected without relocating dependency PASS.
- Exact kernel dataflow routine host test PASS.
- Freestanding GCC -m32 compilation PASS.

This is **not** atomic execution. After the preflight, transfers and
allocations may still fail; there is no complete rollback journal.
GPU is emulated in host RAM. No real GPU DMA, NVMe or verified QEMU boot.
Next: reserve-and-commit object transactions and trusted device fences.
