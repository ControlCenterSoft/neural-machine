# NMOS implementation plan

## Phase 0 — specifications (current)
- [x] Define hardware/software separation.
- [x] Define API contract draft.
- [x] Document GPU feasibility gate.
- [ ] Select documented boot protocol and toolchain.
- [ ] Establish reproducible QEMU boot tests.

## Phase 1 — minimal kernel
- [ ] Freestanding x86-64 boot to serial.
- [ ] Physical and virtual memory management.
- [ ] Interrupts, timer, monotonic clock.
- [ ] Scheduler with dependency-aware runnable queues.
- [ ] Isolated user-space process support.

## Phase 2 — compute system
- [ ] CPU-only HNA inference on NMOS.
- [ ] Memory-object coherence and DMA fencing.
- [ ] PCIe enumeration and safe device abstraction.
- [ ] Dedicated experimental GPU driver.
- [ ] Hardware-verified CPU/GPU execution.

## Phase 3 — API and security
- [ ] Network stack and user-space gateway.
- [ ] Authentication, quotas, request validation, audit logs.
- [ ] Model lifecycle and safe job cancellation.
- [ ] Compatibility adapter for external clients.

## Phase 4 — objective evaluation
- [ ] Equal-quality model comparison.
- [ ] p50/p95 latency, throughput, watts, memory and PCIe bandwidth.
- [ ] CPU-only, GPU-only, static split, dynamic split.
- [ ] Independent review and reproducible public benchmarks.

## Release gate
No production deployment before G0–G5 and security audit.
