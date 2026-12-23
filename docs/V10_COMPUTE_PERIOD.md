# Neural Machine v1.0 — executable compute period

A locally tested C11 reference implementation now evaluates a five-node neural graph: input → two CPU/GPU-labelled branches → join. It implements linear, tanh and add operations, deterministic dependency resolution, validation and transfer counting. **GPU-labelled operations execute on the CPU as a software emulation**, not on a physical GPU. Local checks: 5 passed.

This is not a booted NMOS, GPU driver, trained LLM or a speedup result. The full reference source and tests are provided in the v1.0 source archive in the project conversation; publication of those exact source files to this repository is pending.

## Next acceptance gates
1. Reproduce the reference executor in a booted NMOS/QEMU environment.
2. Add real device buffers, DMA-safe ownership and asynchronous fences.
3. Run real GPU kernels and measure PCIe transfers and end-to-end wall time.
4. Add training, gradient checking, language modeling and matched-quality baselines.

Keep the target platform independent of Linux/CUDA; experimental host tools are temporary. Never test GPU firmware modifications on production hardware.