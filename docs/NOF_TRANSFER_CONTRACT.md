# NOF transfer protocol: request, hardware completion, acknowledge

A CPU/GPU period may only consume an object after the device driver has
confirmed that the requested copy finished and its memory visibility
requirements have been satisfied.

The C11 prototype separates request, acknowledgement and cancellation.
A request transitions the object to MOVING, blocking pins and writes.
An invalid fence cannot complete the move. Failed or cancelled transfers
restore the previous logical residency.

**This code does not perform physical copying.** The acknowledgement function
is a trust boundary: the caller must be a trusted device backend that has
observed a real completion fence. Calling it with success=1 before copying
data would still be incorrect. Concurrency locking and a device-issued
fence type are future requirements.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c \
 neabi/nof_transfer.c tests/test_nof_transfer.c -o /tmp/nof_transfer
/tmp/nof_transfer
```

Future: introduce an opaque driver completion token, buffer backing,
DMA coherency, cancellation on timeout, and integration into the HCCP
scheduler without blocking unrelated CPU/GPU work.
