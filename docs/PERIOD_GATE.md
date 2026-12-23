# Neural Machine: dependency-gated compute periods

A C11 freestanding-friendly gate accepts task inputs as opaque NOF handles.
A task is READY only when all inputs have the required residency and are
not in flight. Start pins inputs, preventing relocation during computation.
Finish requires the matching task token and unpins inputs.

**This is a software state machine, not a GPU execution backend.**
The transfer acknowledgement remains caller-trusted: the test emulates
completion, not actual DMA or GPU fence verification. Task completion tokens
are not cryptographic or device-generated. The current gate does not model
graph edges, output publication, concurrency locking or GPU command queues.
A future trusted NMOS driver must validate hardware completion before
acknowledging a transfer or compute task.

Build:
```sh
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
 neabi/nof_core.c neabi/nof_transfer.c neabi/period_gate.c \
 tests/test_period_gate.c -o /tmp/period_gate
/tmp/period_gate
```
