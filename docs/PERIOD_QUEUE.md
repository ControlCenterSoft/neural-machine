# HCCP Period Queue v0.1

Software reference for two independent logical execution lanes within one
dependency period. A CPU-labelled node and a GPU-labelled node can be ACTIVE
at the same time. A join remains BLOCKED until both finish successfully.
Failed nodes are retryable, and stale completion tokens are rejected.

All calls are synchronous C functions, not OS threads. This module does
not execute work on a GPU or prove simultaneous hardware execution. A
caller-supplied completion ticket is **not a trusted device fence**.
It does not provide NOF residency gating or output publication. Those
must be integrated before actual device dispatch.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/graph_period.c neabi/period_queue.c \
 tests/test_period_queue.c -o /tmp/pq && /tmp/pq
```
