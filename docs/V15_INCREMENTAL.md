# Neural Machine v1.5 — incremental graph execution

This C11 reference executor runs each node exactly once in the topological
order supplied by HCCP, regardless of the order in which graph nodes were
declared. It supports input, dense linear, tanh and add; it rejects undeclared
dependencies and non-finite intermediate outputs.

The GPU designation is **only a scheduling label**. All numerical operations
still execute on CPU. There is no physical CPU/GPU concurrency, memory DMA,
real device synchronization, running NMOS, tokenizer or language model.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/incremental_exec.c \
 neabi/hccp_v09.c tests/test_incremental_exec.c -lm -o /tmp/ie_test
/tmp/ie_test
```

Next gates: freestanding NMOS/QEMU execution, backing memory allocation,
device fences and a validated GPU HAL, training on the same graph representation,
and end-to-end language modeling with quality-matched benchmarks.
