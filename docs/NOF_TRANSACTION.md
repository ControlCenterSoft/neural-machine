# NOF staged object publication (research prototype)

No file paths or directories: a neural output is staged in a private
buffer and becomes visible via an opaque NOF handle after commit.
Prepare and abort do not modify object storage. Commit preflights capacity
and checks the resulting checksum before returning a published handle.

IMPORTANT: This is not a fully atomic or durable transaction. The current
single-threaded prototype can roll back its most recently allocated,
unpinned object when registration or emulated transfer fails. Rollback
invalidates the handle and clears the byte buffers without reusing IDs.
It has no journal, locking, NVMe persistence, power-loss recovery or GPU
driver. Failure during a transfer after the metadata has entered MOVING
is not fully recoverable by the current rollback helper.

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
