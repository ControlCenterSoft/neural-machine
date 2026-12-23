# Neural Machine Gate 09 — Trained-weight parity

CPU-only, 4/4 local tests passed. 28,544 parameters; 100 training steps on synthetic modular sequences. Held-out next-token accuracy 88.73698%. Independent NumPy forward vs PyTorch reference: max absolute logit difference 2.056882878e-6, identical argmax tokens.

This is NOT general typed IR, external pretrained-model import, original ACF or GPU benchmark. Reproduce with `OPENBLAS_NUM_THREADS=1 python -m unittest -v test_gate09` and `python gate09.py`. Requires torch, numpy, scipy. Next: typed full TinyGPT lowering, real licensed model import, compute-matched ACF, physical GPU measurement.