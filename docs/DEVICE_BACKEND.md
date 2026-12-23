# Device Execution Backend v0.1

Introduces a CPU reference backend with explicit submit, execute, poll,
and collect operations for NOF-backed int16 matrix-vector tensors.
Results are returned only after execution, and stale serial numbers are
rejected. Freestanding C11 code is compatible with NMOS kernel builds.

This is NOT asynchronous hardware execution: db_cpu_execute is a synchronous
software call. The ticket is a software generation counter, not a trusted
GPU completion fence. GPU HAL, DMA, VRAM and hardware queues do not exist.
The current prototype is single-slot and not thread-safe. It does not
verify hardware integrity or power-loss recovery.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/nof_core.c neabi/nof_bytes.c neabi/nof_integrity.c \
 neabi/nof_transaction.c neabi/tensor_period.c neabi/device_backend.c \
 tests/test_device_backend.c -o /tmp/db && /tmp/db
```
