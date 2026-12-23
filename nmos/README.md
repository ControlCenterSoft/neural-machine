# Neural Machine OS — bootstrap v0.2

This is a **freestanding Multiboot v1 32-bit boot stub**, not a finished x86-64 OS. It initializes COM1 and reports boot status. It does not depend on Linux at runtime. Linux/GNU tools are used only for cross-development.

Build: `make` (requires GCC with `-m32` support and GNU ld). Inspect: `make inspect`.

With QEMU and GRUB installed, construct a bootable GRUB ISO containing `build/nmos.elf`, then boot with `-serial stdio -display none`. No QEMU boot result is claimed unless explicitly tested.

Security: no network or disk writes; do not boot on production hardware. Next: long-mode transition, IDT, page allocator, scheduler and QEMU CI.
