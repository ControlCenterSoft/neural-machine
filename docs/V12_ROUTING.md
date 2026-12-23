# Neural Machine v1.2 — adaptive heterogeneous routing

A cost-aware decision component estimates CPU-only, GPU-only and parallel
two-branch execution for one compute period. The cost model explicitly includes
queues, input/output transfers, synchronization and a hypothetical overlap
benefit. It enforces a minimum measured quality threshold.

**Critical limitations:** cost and quality inputs must come from future hardware
profiling and task evaluation; the parallel benefit is a user-provided hypothesis.
The BOTH quality policy is conservative, not a learned fusion model.
This code does not execute on a GPU or NMOS. It does not claim acceleration.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/adaptive_route.c tests/test_adaptive_route.c -lm -o /tmp/adaptive_route
/tmp/adaptive_route
```

Future work: remove manually supplied overlap benefit in favor of a calibrated
device-event timeline; build real fences, memory transfers and NMOS execution;
train a routing network with measured latency/quality feedback.
