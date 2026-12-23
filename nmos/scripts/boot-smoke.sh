#!/bin/sh
# Boot the freestanding NMOS neural kernel in QEMU and verify serial output.
set -eu
cd "$(dirname "$0")/.."
for tool in grub-mkrescue qemu-system-i386 timeout mktemp; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "NMOS BOOT TEST BLOCKED: missing $tool" >&2
    exit 77
  fi
done
make -f Makefile.neural
grub-file --is-x86-multiboot build/nmos-neural.elf
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir -p "$tmp/iso/boot/grub"
cp build/nmos-neural.elf "$tmp/iso/boot/nmos.elf"
cat > "$tmp/iso/boot/grub/grub.cfg" <<'CFG'
set timeout=0
set default=0
menuentry "NMOS" {
  multiboot /boot/nmos.elf
}
CFG
grub-mkrescue -o "$tmp/nmos.iso" "$tmp/iso" >/dev/null 2>&1
rc=0
timeout 15s qemu-system-i386 -m 128 -cdrom "$tmp/nmos.iso" -boot d -display none -serial stdio -monitor none -no-reboot > "$tmp/serial.log" 2>&1 || rc=$?
if [ "$rc" -ne 0 ] && [ "$rc" -ne 124 ]; then
  cat "$tmp/serial.log"
  echo "NMOS BOOT TEST FAILED: QEMU exited $rc" >&2
  exit 1
fi
cat "$tmp/serial.log"
grep -Fq 'NMOS: BOOT OK' "$tmp/serial.log"
grep -Fq 'NMOS: CPU NEURAL GRAPH PASS (GPU BRANCH EMULATED)' "$tmp/serial.log"
echo "NMOS BOOT TEST PASSED"
