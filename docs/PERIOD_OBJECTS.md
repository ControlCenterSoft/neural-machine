# HCCP + NOF: one-period object residency simulation

This research integration binds HCCP nodes to versioned NOF handles and
simulates CPU/GPU residency handoffs at dependency edges. It validates
all handles and graph dependencies before changing metadata.

**Not a hardware executor:** no tensors are copied, no physical DMA occurs,
no GPU kernel executes, and successful fence completion is simulated.
This is not safe for concurrent use. The simulated move count does not
represent real transfer cost or performance.

Run: `cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c neabi/hccp_v09.c neabi/period_objects.c tests/test_period_objects.c -o /tmp/period_objects && /tmp/period_objects`

Next: implement physical buffers and driver-verified completion fences,
then combine the runtime with real NMOS boot and neural computation.
