# NMOS QEMU acceptance blocker — 2026-12-23

Recent public GitHub Actions runs reported job=boot, conclusion=failure,
with an empty steps list in the GitHub Jobs API. This means the available
metadata does not establish that the build or QEMU command actually ran.
Do not attribute the failure to NMOS kernel code without logs.

Verified independently on mgm:
- ELF32 freestanding kernel builds and passes grub-file Multiboot validation.
- Exact kernel graph smoke routine runs as a host test.
- Exact kernel dataflow smoke routine runs as a host test.

Not verified: QEMU boot, serial markers from booted NMOS, actual GPU.

Next diagnostic:
1. Check GitHub Actions account/runner availability and job annotations in UI.
2. Run nmos/scripts/boot-smoke.sh in an isolated VM/container with QEMU,
   grub-mkrescue and build dependencies installed.
3. Save serial log and confirm all PASS markers; fail on any FAIL marker.
4. Do not deploy experimental kernel on production HMD hardware.
