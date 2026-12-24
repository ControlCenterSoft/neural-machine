# Neural Machine Gate36 — fail-closed GPU measurement acceptance

**2026-12-24: 10/10 tests executed locally and passed** using Python 3 standard library (0.010 seconds). The tests exercise valid results, skipped results, false `gpu_measured`, missing GPU identity, absent transfer results, NaN, zero timings, missing files, symlinks and oversized files.

## Defect found and fixed
Gate35 previously treated the GPU benchmark child process's exit code 0 as success even when Gate34 wrote `{"status":"skipped","gpu_measured":false}` (for example CUDA unavailable). **This was a false-positive acceptance risk**, not evidence that a false-positive run actually occurred.

Gate35's published CLI now calls `Gate36.verify_gpu_artifact` after child completion. It requires `status=measured`, `gpu_measured=true`, a nonempty GPU identity and finite positive H2D and D2H timings/bandwidth. Any missing/invalid result is rejected and the guard exits nonzero. This is a measurement-result contract, not proof of actual physical data transfer against a malicious producer; real telemetry provenance still requires trusted host instrumentation.

## Reproduce
`PYTHONPATH=research/gate36 python -m unittest -v research/gate36/test_acceptance.py`

## Limits
- The **published Gate35/Gate36 integration** was patched in GitHub; its full end-to-end CUDA test was **not run** on real GPU hardware.
- No RTX 2080 Ti, GPU power/temperature cap enforcement, PCIe/NVMe measurements, real pretrained weights or token generation benchmarks were performed.
- GitHub Actions CI green status is not verified. Do not equate 10 local tests with successful GitHub CI.
- The GPU safety guard is only a supervisory polling process, not a hardware-enforced 68°C / 85% limit.
- No production infrastructure changes.

**Next primary gate:** obtain pinned, licensed pretrained model weights and tokenizer; authenticate SHA-256 from trusted upstream, validate real-model tokenization/logits, then benchmark on authorized hardware.
