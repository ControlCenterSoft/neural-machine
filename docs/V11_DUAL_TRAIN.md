# Neural Machine v1.1 — trainable cooperative cell

This release adds a dependency-free C11 **trainable** two-branch neural cell
with analytic gradients and gradient descent. The two branches are mathematical
components intended for eventual CPU/GPU placement; **both run on the CPU today**.

The target is one system: HNA neural graph + HCCP scheduler + NMOS kernel +
independent GPU backend + authenticated API. No Linux or CUDA is planned in
the final operating system, though host compilers remain research tools.

## Reproduce
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/dual_train.c tests/test_dual_train.c -lm -o /tmp/dual_train
/tmp/dual_train
```

## Acceptance gates
1. Gradient finite-difference verification, randomized tests and numerical bounds.
2. Connect trainable operations to HCCP's multi-input graph.
3. Boot NMOS in QEMU and execute identical CPU inference values.
4. Implement DMA-safe buffer ownership, real device fences and GPU compute.
5. Demonstrate synchronized CPU/GPU execution with hardware traces.
6. Implement tokenizer, sequence model, language training and API.
7. Compare quality-matched throughput, energy and latency with baselines.

No trained LLM, physical GPU parallelism, or 10x speedup is claimed.
