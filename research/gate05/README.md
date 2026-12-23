# Neural Machine — Gate 05: Expert Residency
**Verified:** 14/14 Python stdlib unit tests on 2026-12-23. **Synthetic cache simulation only**, not a GPU benchmark.

## Counterexample to the task-routing claim
100 experts × 2048 MB = 204,800 MB; VRAM expert cache 12,288 MB, RAM cache 225,280 MB, 10 tasks, 4 experts/task, 128 tokens/task. Task and token routing choose **identical experts** within each task.

| Metric | Task routing | Token routing |
|---|---:|---:|
| Activation calls | 40 | 5,120 |
| NVMe transfer | 81,920 MB | 81,920 MB |
| Host-to-GPU transfer | 81,920 MB | 81,920 MB |
| VRAM cache hits | 0 | 5,080 |
| VRAM evictions | 34 | 34 |

**Conclusion:** fewer routing calls do not automatically mean fewer transferred bytes when cache locality is identical. Savings require reduced expert churn/cache misses or better prefetch.

## Reproduction
`cd research/gate05 && python3 -m unittest -v test_residency && python3 experiment.py`

## Limits and safety
No physical allocations, real I/O, CUDA events, transfer overlap, pinned buffers, training or token generation. Assumed bandwidth is not measured. The serial transfer-duration sum in the simulator is not measured elapsed time and is not a universal bound. In-flight experts are not pinned, so this is not a safe production cache manager.

## Next
Measure changing experts per token; add pin/unpin and async event semantics; measure real PCIe/NUMA/NVMe and GPU traffic on authorized host; develop NMB parity and autoregressive ACF with matched Transformer baseline. Preserve the primary goal: task-specific quality approaching >400GB model artifacts at 15–30 tok/s on 22GB GPU, 256GB RAM, 2TB NVMe.
