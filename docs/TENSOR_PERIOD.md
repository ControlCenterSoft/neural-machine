# Tensor Period v0.1
Actual signed int16 matrix-vector computation with versioned NOF object buffers, checksum checks, and RAM-to-emulated-VRAM movement. The sample computes [20,47] and rejects a deliberately corrupted tensor.

All operations are CPU-executed; VRAM is emulated in host RAM. This does **not** implement GPU acceleration or hardware concurrency. Fixed capacity: 256 tensor elements, 8 objects. No QEMU boot, persistent storage, device fences or neural language training. Intermediate relocation is not fully transactional.

Build: cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic neabi/nof_core.c neabi/nof_bytes.c neabi/nof_integrity.c neabi/nof_transaction.c neabi/tensor_period.c tests/test_tensor_period.c -o /tmp/tensor_test && /tmp/tensor_test
