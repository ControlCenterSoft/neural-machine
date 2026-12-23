# HCCP v0.9: dependency-aware heterogeneous periods

**Target platform:** Neural Machine OS (NMOS). The C11 prototype is freestanding-friendly
but is not yet executing inside NMOS or on physical GPU hardware.

## Changes
- Each node supports up to 8 dependencies.
- CPU/GPU queues have separate availability timelines.
- Cross-device dependency edges include output-size-based transfer estimates.
- A join begins only after every required producer is ready.
- Detects duplicate IDs, duplicate dependencies, missing dependencies and cycles.
- Explicit checks prevent 64-bit time arithmetic overflow.

## Model limitations
- All durations are synthetic ticks, not hardware measurements.
- The algorithm is greedy, not guaranteed optimal.
- PCIe DMA engines, transfer contention, memory capacity, power and real fences
  are not modeled.
- This module is a scheduler, not a trainable LLM or an operating system kernel.

## Verification
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/hccp_v09.c tests/test_hccp_v09.c -o /tmp/hccp_v09
/tmp/hccp_v09
```

## Next acceptance gates
- Verify against exhaustive search for small DAGs.
- Integrate HCCP nodes with NE-ABI and real tensor operations.
- Execute CPU-only neural graph in booted NMOS/QEMU.
- Implement actual GPU data transfer and event synchronization.
- Benchmark wall-clock and task quality against existing baselines.
