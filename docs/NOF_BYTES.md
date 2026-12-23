# NOF byte-backed research backend

Adds actual byte buffers to NOF handles and copies data between two distinct
host-memory arrays representing RAM and **emulated VRAM**. Each transfer
copies and verifies the bytes before confirming the metadata fence.
Versioned updates reject stale handles; pinned objects cannot move.

This is not a GPU transfer, DMA engine, NVMe driver or persistent storage.
Both arrays are host RAM. This reference backend has fixed capacity, is not
thread-safe, and has no crash recovery. It is intended for future replacement
with NMOS physical memory and a trusted GPU device backend.

Test:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c \
 neabi/nof_bytes.c tests/test_nof_bytes.c -o /tmp/nof_bytes
/tmp/nof_bytes
```
