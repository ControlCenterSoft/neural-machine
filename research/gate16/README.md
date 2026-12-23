# Neural Machine Gate 16 — Evidence availability versus answer accuracy

**14/14 Python stdlib tests passed locally** on 2026-12-23. 240 synthetic device-code records, 120 held-out facts initially absent from index.

| Condition | Accuracy | Abstention |
|---|---:|---:|
| Closed book | 0% | 100% |
| Retrieval before insertion | 0% | 100% |
| Oracle context | 100% | 0% |
| Retrieval after insertion | 100% | 0% |

Unknown-device abstention: 100% for 50 negative queries. All results are by construction, **not an LLM evaluation**. The executor is a deterministic exact-identifier matcher, not a neural model. No semantic retrieval, independent language generalization, GPU benchmark or tokens/sec measured.

Reproduce: `cd research/gate16 && python3 -m unittest -v test_gate16 && python3 gate16.py`.

**Scientific gate:** stop treating synthetic exact-match benchmarks as evidence of intelligence. Import a genuinely licensed pretrained small language model with tokenizer/logit parity, evaluate frozen-model closed-book/retrieved/oracle on independent natural-language documents, and compare native ACF against compute-matched Transformer. The 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tok/s goals remain unverified.