# Neural Dataflow Period — HCCP + NOF reference execution

Three-node CPU/GPU-labelled graph with actual byte-backed output objects.
Each node is executed once, dependency outputs are transferred to the
destination logical tier, and a dependent join is executed only after
both parents have finished. The example computes 3 + 4 + 1 = 8.

The GPU tier is **ordinary host RAM**; GPU-labelled tasks execute on CPU.
The module is a deterministic proof of dataflow semantics, not hardware
concurrency, DMA, GPU acceleration or a trained language model. Object
capacity is fixed; this is a tiny byte-valued demonstration, not tensor
storage or persistent NOF.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/nof_core.c neabi/nof_bytes.c neabi/graph_period.c \
 neabi/hccp_v09.c neabi/period_dataflow.c \
 tests/test_period_dataflow.c -o /tmp/pd_test
/tmp/pd_test
```

Next: actual tensor buffers, device-issued completion fences, parallel
execution, NMOS boot verification, crash-consistent object persistence.
