# Parallel Tensor Host Acceptance — 2026-12-23

## What ran
Two POSIX CPU threads each execute a real signed-int16 NOF tensor matrix-vector
operation in independent object stores. A synchronization gate ensures both
worker threads are alive before they are released to calculate. HCCP's two
logical lanes are active, and a dependent join is rejected until both workers
have completed and their results have been checked. Final output is [12,27].

Result on mgm:
`parallel_tensor_host: 2 concurrent CPU threads, NOF tensors, HCCP join PASS`

## Why this matters
This is the first test with *actual independent operating-system worker
threads*, rather than just two ACTIVE state labels. Separate NOF stores
avoid concurrent writes to the prototype's non-thread-safe allocator.

## Limits
- Both workers are CPU threads. GPU instructions, hardware VRAM and DMA are
  **not** involved.
- The start gate proves both threads existed concurrently; it does not
  measure speedup or prove that their arithmetic overlapped on two physical
  cores.
- Completion is acknowledged by the test controller after pthread_join,
  not by an authenticated device fence.
- This is a Linux host acceptance test, not a booted NMOS kernel test.
- The shared NOF allocator is still not thread-safe. Production requires
  a concurrency-safe allocator, device queues and failure recovery.

## Reproduce
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic -pthread \
 neabi/nof_core.c neabi/nof_bytes.c neabi/nof_integrity.c \
 neabi/nof_transaction.c neabi/tensor_period.c neabi/graph_period.c \
 neabi/period_queue.c tests/test_parallel_tensor_host.c -o /tmp/parallel_tensor
/tmp/parallel_tensor
```

## Next gates
1. Add an explicit device backend interface (CPU host, GPU hardware).
2. Make NOF allocator concurrent and failure-safe.
3. Run real GPU tensor kernels, validate output and hardware completion.
4. Confirm NMOS QEMU boot, then port device event processing to NMOS.
5. Benchmark wall time, queue delay, transfer time and power.
