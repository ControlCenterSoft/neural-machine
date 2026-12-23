# NMOS neural boot milestone

This adds a freestanding fixed-point neural inference demonstration to the
Multiboot NMOS bootstrap. It computes a two-branch graph with Q16.16 arithmetic
and prints a success/failure marker over serial. The 'GPU' branch is **CPU
emulation**, not physical GPU execution. It runs in 32-bit protected mode;
x86-64 long mode is still pending.

Build on a compatible host: `cd nmos && make -f Makefile.neural`.
Validate the Multiboot header with `grub-file --is-x86-multiboot build/nmos-neural.elf`.
The actual QEMU boot must be tested separately; ELF validation is not proof of boot.

The target OS remains independent of Linux and CUDA at runtime.
No production installation, GPU driver, API, training or LLM is present.
