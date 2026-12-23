# NOF staged object publication (research prototype)

No file paths or directories: a neural output is staged in a private
buffer and becomes visible via an opaque NOF handle after commit.
Prepare and abort do not modify object storage. Commit preflights capacity
and checks the resulting checksum before returning a published handle.

IMPORTANT: This is not a fully atomic or durable transaction. The current
single-threaded prototype has no allocator rollback if registration or
emulated transfer fails after nb_create. It has no journal, locking,
NVMe persistence, power-loss recovery or GPU driver. Such failures are
reported without publishing a handle, but may consume a slot.

The staging buffer is bounded to 4096 bytes; both memory tiers are RAM.
Future NMOS must add reserve/commit/rollback at the allocator level,
durable version records and trusted hardware completion fences.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/nof_core.c neabi/nof_bytes.c neabi/nof_integrity.c \
 neabi/nof_transaction.c tests/test_nof_transaction.c \
 -o /tmp/nof_transaction && /tmp/nof_transaction
```
