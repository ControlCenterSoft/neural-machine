# Neural Machine Gate26 — Repository CI and reproducibility

Date: 2026-12-24.

## Delivered
- Added `.github/workflows/research-regression.yml`, with push/PR/manual triggers and two independent jobs.
- Standard-library job: Gates 12, 15, 16, 17, 20, 23.
- PyTorch job: Gates 19, 21, 22, 24 and Gate25 source-contract tests.
- Least-privilege `contents: read`, concurrency cancellation, job timeouts.
- Locally re-executed Gate24 + Gate25 tests: **10/10 passed**.
- Locally re-executed Gates 12, 15, 16, 17, 20 and 23: **79/79 passed** (16+12+14+14+13+10).

## GitHub Actions outcome — IMPORTANT
First GitHub Actions run [#1](https://github.com/ControlCenterSoft/neural-machine/actions/runs/51438707111), commit `6f7ee4213152e835c8926562aff38b45016e1394`, **completed with failure**. Both jobs were reported as failed. The GitHub job-step endpoint returned empty step lists and the job-log endpoint returned HTTP 404 BlobNotFound. **Cause not determined**. Do not claim CI success or assume tests executed on GitHub runners. This may require reviewing repository Actions settings / runner availability or GitHub billing in the GitHub UI. No automatic retry is claimed.

## Primary project status
- ACF is not shown to outperform dense baseline on quality or CPU latency.
- No genuine licensed pretrained model has been imported with independent tokenizer/logit parity.
- No physical RTX 2080 Ti / RAM / NVMe benchmark, 15–30 tok/s result or large-model-quality equivalence has been verified.
- No production infrastructure changes.

## Reproduce locally
From a checkout with PyTorch/NumPy/SciPy/Safetensors:
`PYTHONPATH=research/gate22:research/gate24:research/gate25 OPENBLAS_NUM_THREADS=1 python -m unittest discover -s research/gate24 -p 'test_*.py' -v`
`PYTHONPATH=research/gate22:research/gate24:research/gate25 OPENBLAS_NUM_THREADS=1 python -m unittest discover -s research/gate25 -p 'test_*.py' -v`

The Actions workflow lists the other test commands.
