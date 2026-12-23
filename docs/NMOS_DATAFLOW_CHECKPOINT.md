# NMOS integrated dataflow checkpoint

## Verified on mgm
- A 3-node HCCP graph runs with byte-backed NOF outputs in a host test.
- The CPU-labelled source produces 3, GPU-labelled source produces 4, and the dependent join adds 1 to obtain 8.
- Exactly one logical cross-tier byte copy is counted in the test.
- Missing dependencies are rejected.
- The same dataflow routine is linked into the freestanding NMOS ELF32 kernel.
- The Multiboot header was verified with grub-file.

## Boundaries
- GPU-labelled operations run on CPU; emulated VRAM is host RAM.
- The host integration test passed; actual QEMU execution of the kernel routine has not been confirmed.
- No tensor training, DMA, GPU HAL, crash-consistent object persistence, or 64-bit OS yet.
- The demonstration is byte-valued and fixed-capacity; it is not an LLM benchmark.

## Next priorities
1. Confirm real QEMU boot serial markers and diagnose failing CI runs.
2. Execute identical dataflow and neural arithmetic on the booted NMOS.
3. Add real tensor storage and versioned output publication with rollback.
4. Implement hardware completion tokens and device queues.
5. Establish x86-64 kernel memory mapping and NVMe object persistence.
6. Train a language model and benchmark against quality-matched baselines.
