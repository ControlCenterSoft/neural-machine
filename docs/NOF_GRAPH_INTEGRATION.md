# NOF + HCCP byte-backed integration smoke test

This integration test uses real host-memory byte copies and event-driven
dependency gating. A CPU-labelled task finishes, its output object is copied
to an emulated VRAM array, and a dependent GPU-labelled task becomes eligible.
Pinned inputs cannot be moved while the task is active.

**Important:** GPU is a label, not a physical accelerator. The test drives
task completion manually and does not implement a trusted hardware completion
path. It does not provide parallel hardware execution, a running NMOS, or
durable object storage.

Reproduce:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/nof_core.c neabi/nof_bytes.c neabi/graph_period.c \
 neabi/hccp_v09.c tests/test_nof_graph_integration.c \
 -o /tmp/nof_graph && /tmp/nof_graph
```
