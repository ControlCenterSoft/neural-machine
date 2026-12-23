# Neural Machine v0.7 — deterministic CPU neural graph

This adds a small C11 inference graph with input, dense linear, tanh and add nodes.
The executor is designed for later integration with NE-ABI and NMOS, but it does
not yet use the NE-ABI scheduler or run on NMOS. It does not implement training,
language modeling, GPU execution, device memory or concurrent scheduling.

## Test
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/neural_exec.c tests/test_neural_exec.c -lm -o /tmp/neural_exec_test
/tmp/neural_exec_test
```

Local test outcome: 3 checks passed (numeric result, missing dependency,
duplicate ID). This is not a hardware performance benchmark.

## Next
1. Add gradient computation and finite-difference gradient checks.
2. Connect execution nodes to NE-ABI dependency graph.
3. Build an x86-64 NMOS QEMU boot target and verify actual serial output.
4. Implement a measured GPU backend only on isolated hardware.
