# Neural Machine Gate33 — bounded hardware benchmark

Reproducible, non-destructive CPU, RAM-copy, temporary filesystem and optional CUDA-availability probe. Does NOT change production infrastructure. It measures only the machine on which it is executed, not the user's RTX 2080 Ti host unless explicitly run there.

Usage: `PYTHONPATH=research/gate33 python -m unittest -v research/gate33/test_benchmark.py` and `python research/gate33/benchmark.py --out results.json --cpu-n 256 --ram-mib 32 --fs-mib 8 --repeats 3`.

Tests cover bounds, array integrity, temporary-file cleanup, GPU availability reporting and a small end-to-end run. Benchmarks report raw sample timings rather than inferred external hardware performance. Temporary files are confined to a newly created subdirectory and removed after each run; no destructive changes to existing data.

Measurement caveats: Matmul throughput is NumPy/BLAS CPU performance, not Transformer inference; RAM copy may be served from cache; filesystem reads are likely cached and do not establish NVMe bandwidth; fsync does not prove physical power-loss safety; PCIe/VRAM bandwidth is not measured. No trained LLM is executed, no tokens/sec are reported. Do not claim RTX 2080 Ti 22GB, 256GB RAM or 2TB NVMe measurements without running on that host.

Pretrained-model priority: Public model card for openai-community/gpt2 reports MIT license and a 548MB Safetensors checkpoint, but weights/tokenizer were not downloaded here; DNS/network access to Hugging Face failed. Real-model import and independently verified tokenizer/logit parity remain blocking criteria.
