# Gate34 — bounded CUDA transfer and GPU operation probe

A real, **non-destructive** GPU benchmark intended to be run only on an authorized research host. It measures pinned host RAM→VRAM and VRAM→host transfers and an in-place GPU add with CUDA event timing. It uses up to 64 MiB per tensor and at most 20 repetitions, and leaves no persistent files except the explicitly requested JSON result. It never changes GPU power limits, clock speeds, services or model weights.

**Local verification (2026-12-24): 11/11 tests passed** in a CPU-only PyTorch environment. Actual probe output: `status=skipped`, `reason=CUDA not available`, `gpu_measured=false`. No GPU throughput figures have been produced or inferred. The published code is equivalent to the locally tested version; a clean GitHub checkout and GitHub Actions green run remain unverified.

Reproduce from repository root: `PYTHONPATH=research/gate34 python -m unittest -v research/gate34/test_gpu_probe.py`. On an authorized GPU host with CUDA-enabled PyTorch: `python research/gate34/gpu_probe.py --mib 8 --repeats 5 --out gate34_gpu_results.json`.

**Safety:** The probe does not enforce a GPU utilization, temperature or power cap; the operator must monitor local thermal policies. It is not a continuous stress test. Avoid running on a busy production GPU without approval. CUDA event timings are not full end-to-end latency; effective transfer rates are specific to pinned memory and hardware. No concurrent CPU/GPU compute, NVMe-to-GPU transfers, LLM inference or tokens/sec are measured. No pretrained model was imported. The 15–30 tok/s and large-model-quality target remain unverified.
