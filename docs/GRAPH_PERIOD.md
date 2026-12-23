# Graph Period: event-driven CPU/GPU scheduling

A freestanding-friendly C11 state machine for HCCP node dependencies.
It allows one active task per logical CPU and GPU lane, simultaneously.
Nodes become eligible only after all parent nodes are explicitly completed.
A failed task becomes eligible for retry; invalid completion tokens are
rejected. No simulated clock is used to infer completion.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/graph_period.c \
 neabi/hccp_v09.c tests/test_graph_period.c -o /tmp/gp_test
/tmp/gp_test
```

Limitations: task completions are software-provided; the API does not
verify hardware fences, NOF residency or actual computation. The scheduler
does not yet validate cycles at initialization (use hc9_schedule before
gp_init), enforce memory capacity, or guarantee fairness. It is not
thread-safe. A GPU-labeled lane is not a GPU driver.
