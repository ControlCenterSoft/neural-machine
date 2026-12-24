# Neural Machine Gate37 — GPU result freshness and stale-file audit

Found a second false-positive risk after Gate36: a pre-existing, valid-looking `measured` JSON result could be reused by a subsequent GPU guard run whose child exited 0 without writing fresh output. Gate35 now refuses to run when the requested output path exists (including dangling symlinks), and validates that a result was written no earlier than the current run's recorded start time. It then applies Gate36 semantic acceptance. This prevents accidental stale-file reuse; it does not authenticate hostile concurrent writers or GPU telemetry.

Local verification: **6 manual smoke assertions passed** on the exact Gate37 helper source reconstructed in the container. A 9-case unittest suite is published but has not been executed from a clean GitHub checkout. No GPU hardware used. The patched Gate35 CLI integration has not been tested end-to-end on GPU. GitHub CI green status not confirmed.

Reproduce: `PYTHONPATH=research/gate37 python -m unittest -v research/gate37/test_freshness.py`.

Safety: The guard still polls sensors, not hardware-enforced 68°C / 85% limits. No production changes. No real pretrained checkpoint, physical RTX 2080 Ti/PCIe/NVMe timings or tokens/sec measured. Original Neural Machine acceptance gates remain blocked on verified licensed weights and actual hardware measurements.
