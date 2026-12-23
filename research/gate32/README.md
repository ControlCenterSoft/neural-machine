# Neural Machine Gate32 — independently checked local GPT-2 checkpoint parity

2026-12-24: **5/5 local tests passed** using the Gate30 synthetic 1-layer random-weight checkpoint and the existing Gate27 NumPy executor, Gate29 BPE tokenizer and Gate30 runtime. A separately implemented PyTorch GPT-2 forward compared logits after encoding English, Russian/emoji and Japanese prompts.

Max absolute logit differences: English 1.4405929046890087e-08; Russian+emoji 1.3219905489747497e-08; Japanese 1.361304315106171e-08. All argmax positions agreed. These are CPU measurements on synthetic weights, NOT pretrained weights.

The CLI is designed to accept a local real GPT-2 checkpoint containing `config.json`, `model.safetensors`, `vocab.json`, `merges.txt`. Run from repository root:

`PYTHONPATH=research/gate27:research/gate29:research/gate30:research/gate32 python -m unittest discover -s research/gate32 -p 'test_*.py' -v`

`PYTHONPATH=research/gate27:research/gate29:research/gate30:research/gate32 python research/gate32/verify.py --model-dir /path/to/verified/gpt2 --prompt 'Hello world' --prompt 'Привет' --output parity.json`

**Critical limitations:** Real pretrained weights were NOT downloaded or evaluated; their license, provenance, SHA-256 from an independent trusted source, official tokenizer parity and Hugging Face Transformers parity remain unverified. Comparing NumPy against separately coded PyTorch using the same checkpoint is valuable but does not independently establish official model semantics. The Gate30 manifest hashes local files, but without an authenticated upstream digest does not establish provenance. No RTX 2080 Ti or NMOS measurements. Direct DNS for huggingface.co, github.com and raw.githubusercontent.com failed in the local container. GitHub connector can publish code but cannot supply checkpoint binaries.

Next: acquire pinned, licensed pretrained GPT-2 weights and tokenizer through authorized download, verify against upstream digests, run this CLI, compare with trusted Transformers reference, then test natural-language generation and hardware performance. No production changes.
