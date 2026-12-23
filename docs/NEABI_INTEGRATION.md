# NE-ABI v0.6 — shared HNA/NMOS interface

This is a freestanding-compatible C11 contract for graph nodes and versioned memory objects.
It is a **deterministic simulator**, not a GPU executor or new language model.

- Unique nonzero node IDs and acyclic dependencies.
- CPU/GPU compute queues and cross-device edge penalties in abstract ticks.
- Version-checked memory ownership handoff.
- No CUDA, Linux runtime, PyTorch or network dependency for this module.
- No actual GPU access, DMA, parallel CPU/GPU execution or learning.

Build locally using a C11 compiler:
`cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/neabi.c tests/test_neabi.c -o /tmp/neabi_test && /tmp/neabi_test`

Next: integrate the graph representation into a trainable cell and a freestanding NMOS runtime.
Hardware benchmarks and QEMU boot tests remain separate mandatory acceptance gates.
