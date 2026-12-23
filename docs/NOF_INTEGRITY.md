# NOF Integrity v0.1

Freestanding-friendly C11 reference for per-object checksums, versioned
integrity records and corruption detection. The checksum is FNV-1a and
**not cryptographically secure**. No persistent journal, transactional
update or device authentication is implemented.

The test deliberately corrupts the emulated VRAM array and confirms that
integrity verification fails. It also checks version invalidation.

Important limitation: the current byte-backed backend permits copying a
corrupted buffer back to RAM. Integrity validation must become a mandatory
gate in the future trusted transfer backend, not an optional caller check.
No GPU hardware, NVMe persistence or running NMOS is involved.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c \
 neabi/nof_bytes.c neabi/nof_integrity.c tests/test_nof_integrity.c \
 -o /tmp/nof_integrity && /tmp/nof_integrity
```
