# NOF Integrity v0.1

Freestanding-friendly C11 reference for per-object checksums, versioned
integrity records and corruption detection. The checksum is FNV-1a and
**not cryptographically secure**. No persistent journal, transactional
update or device authentication is implemented.

The test deliberately corrupts the emulated VRAM array and confirms that
integrity verification fails. It also checks version invalidation.

The new ni_move_checked() rejects corrupted source objects before copying
and checks the destination after copying. The lower-level nb_move() API
remains unchecked and can still be called directly; the future trusted
NMOS backend must enforce integrity at the lowest device boundary.
This prototype has no locking or recovery from a post-copy integrity failure.
No GPU hardware, NVMe persistence or running NMOS is involved.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c \
 neabi/nof_bytes.c neabi/nof_integrity.c tests/test_nof_integrity.c \
 -o /tmp/nof_integrity && /tmp/nof_integrity
```
