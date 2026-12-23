# Neural Machine OS (NMOS) — architecture decision record 0001

Status: PROPOSED / research, not a bootable OS.

## Mission
A purpose-built x86-64 operating system for the HNA heterogeneous computation graph.
The final OS must not depend on Linux, CUDA, or PyTorch. These may be used solely
as temporary experimental baselines on a separate research host.

## Non-goals
Desktop GUI, general-purpose compatibility, production deployment in v0.x,
claims of 10x speedup without measurements.

## Trust boundaries
- Unprivileged API gateway exposes authenticated HTTPS inference/jobs/metrics.
- Privileged kernel owns address spaces, device mappings, interrupts, DMA,
  task queues, scheduling and memory coherence.
- GPU driver is isolated behind a capability-checked HAL.
- No arbitrary command execution through inference endpoints.
- External tool execution requires separately authorized, audited integration.

## Hardware bootstrapping
1. QEMU x86-64 + serial console, boot via standard boot protocol.
2. Physical memory map, page tables, exception/interrupt handling.
3. Deterministic task scheduler and monotonic clock.
4. PCIe enumeration and IOMMU-aware DMA mapping.
5. Storage/network drivers, user/kernel isolation.
6. GPU bring-up feasibility study on a dedicated test card.

## GPU feasibility gate
RTX 2080 Ti is not assumed to be programmable without vendor firmware.
Do not attempt firmware modifications on production hardware. Before promising
inference on NMOS, demonstrate safe enumeration, initialization, memory
management, command submission, synchronization, and a validated compute
kernel on an isolated test system. A failure at this gate blocks bare-metal
GPU acceleration; it does not invalidate HNA experiments.

## Graph scheduler contract
Node: ID, dependency IDs, device eligibility, estimated runtime, input/output
object IDs, deadline and cancellation token.
Memory object: ID, version, physical owner, valid replicas, DMA fences.
Operations are runnable only when all dependencies and data transfers complete.
Cross-device writes require explicit ownership handoff or a defined reduction.
Optimize measured makespan, not nominal per-node speed.

## API boundary
The API gateway is a user-space service. Initial contract lives in
api/openapi.yaml. Production TLS, credentials and rate limits must be implemented
and tested before exposure beyond an isolated development network.

## Verification gates
G0: boot to serial in QEMU and exit cleanly.
G1: page allocator, interrupts, deterministic scheduling, fault tests.
G2: network API with auth and resource quotas.
G3: CPU-only HNA execution on NMOS.
G4: validated GPU HAL and memory coherence.
G5: matched-quality benchmark against reference implementations.

No production HMD services are modified by this repository.
