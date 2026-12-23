# NOF core — freestanding-friendly object metadata for NMOS

This C11 module uses opaque numeric handles, versions, residency tiers,
pin counts and transfer fences. It exposes **no files or directories**.
Pinning prevents relocation or writes while a computation holds an object.
Stale handles cannot be used after version increment.

## Build
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c tests/test_nof_core.c -o /tmp/nof_core
/tmp/nof_core
```

## Boundary
Metadata only: there is no allocation, byte storage, NVMe driver, DMA,
GPU command execution, atomic transactions or real device fence handling.
Not thread-safe. A future NMOS kernel must supply locking and a verified
device completion signal before calling nof_finish_move(success=1).

## Next integration
Bind HCCP node input/output handles to NOF pins, schedule transfers with
real hardware fences, and verify that stale-version or in-flight accesses
are rejected. Do not equate metadata transfers with actual VRAM copies.
