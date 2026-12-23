# Neural Machine Gate22 — independent documents

**7/7 local CPU tests passed**. 10 original training sentences, 4 distinct held-out sentences; 3 seeds, 160 steps, 22,372 dense vs 22,340 ACF parameters. Mean held-out accuracy dense 23.2205%, ACF 21.4193%; loss 2.584373 vs 2.608652; batch8 median latency 0.410663 vs 0.591818 ms. **Negative result** for ACF. Parameter counts matched within 0.15%; active FLOPs/training compute not matched. No pretrained weights or GPU benchmarks. Reproduce with `python -m unittest -v test_gate22` and `python experiment.py --steps 160 --out results.json`.
