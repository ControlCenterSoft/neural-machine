# NMOS boot verification gate

The project must demonstrate actual QEMU serial output before claiming that
NMOS boots. A freestanding ELF build and a Multiboot header check are necessary
but insufficient.

Run `sh nmos/scripts/boot-smoke.sh` on an isolated development host with
GCC multilib, GNU ld, GRUB, xorriso and QEMU. The script constructs a temporary
ISO, boots with serial output, and asserts both boot and neural computation
markers. Missing tools return exit code 77 (blocked, not passed).

Host-only arithmetic regression:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic nmos/kernel/neural_fixed.c tests/test_neural_fixed_vectors.c -o /tmp/nmos_vectors
/tmp/nmos_vectors
```

As of 2026-12-23 the available GitHub Actions runs 51334057063 and
51334046463 failed without accessible step logs. Root cause is not established.
No QEMU boot success is claimed.

The current boot stage is ELF32/Multiboot, not an x86-64 kernel. The second
branch of the computation is CPU-emulated, not executed on GPU.
