# HCCP Placement Policy v0.1

Freestanding integer-microsecond reference selector for CPU versus GPU.

It accounts for compute time, queue delay, synchronization, input locality
and estimated transfer overhead. GPU is selected only when its estimated
end-to-end cost is strictly lower. Unavailable GPU falls back to CPU.
Overflow is rejected. This is a deterministic policy, not measured GPU
performance. No physical GPU execution or concurrent queues are implemented.

Both alternatives assume the same numerical quality; the caller must
validate precision/accuracy independently. Output transfers, tensor size,
multiple input objects, resource pressure, power consumption, and a
parallel BOTH option are future extensions.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/placement_policy.c tests/test_placement_policy.c \
 -o /tmp/hccp_placement && /tmp/hccp_placement
```
