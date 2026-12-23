# Neural Machine v1.3 — versioned CPU/GPU memory ownership

A freestanding C11 metadata state machine provides single-owner memory
objects, transfer initiation, unique fences, completion and version-checked
writes. A transfer makes the object unreadable until acknowledged; a failed
transfer retains the previous owner. A successful write increments its version.

**Not implemented:** physical allocation, RAM/VRAM copies, DMA, GPU fences,
multi-reader coherence, concurrency locks, interrupts or a running NMOS.
The API is deliberately fail-closed but not thread-safe. It must not be used
as a real hardware memory manager without synchronization and driver support.

Build and test:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/coherent_memory.c tests/test_coherent_memory.c -o /tmp/cm_test
/tmp/cm_test
```

Next gates: model-check state transitions, add actual buffer ownership and
locks, integrate with HCCP graph scheduling, run CPU inference in booted NMOS,
then implement and verify independent GPU backend on dedicated hardware.
