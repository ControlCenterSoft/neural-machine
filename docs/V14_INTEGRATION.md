# Neural Machine v1.4 — first integrated compute period

The period runtime integrates HCCP v0.9 planning, the neural graph executor
and coherent-memory metadata. It schedules the dependency graph, validates
that each mathematical input is declared as a scheduling dependency, tracks
memory ownership and counts simulated cross-device handoffs.

**All mathematical execution remains on the host CPU.** GPU assignments are
logical labels only; there are no physical GPU commands, DMA or device fences.
This is a deterministic integration test, not a concurrency benchmark.
The target remains a standalone NMOS and an original trainable HNA model.

Reproduce:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/period_runtime.c neabi/neural_exec.c neabi/hccp_v09.c \
 neabi/coherent_memory.c tests/test_period_runtime.c -lm -o /tmp/pr_test
/tmp/pr_test
```

Known limitations: re-evaluates the graph prefix for each node, fixed-size
static buffers, no memory allocator, no concurrency or hardware isolation,
no gradient propagation through the integrated executor, no QEMU boot result.

Next: implement per-node execution and gradients, QEMU-verified NMOS boot,
actual memory backing and hardware GPU driver feasibility.
