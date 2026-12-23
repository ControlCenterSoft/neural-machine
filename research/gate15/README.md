# Neural Machine Gate 15 — External Memory Without Weight Updates

Date: 2026-12-23. Local Python standard-library experiment; **12/12 unit tests passed**.

## Result
150 initial synthetic records and 150 newly inserted records. Exact lexical lookup on the 150 newly inserted questions: accuracy **0% before insertion, 100% after insertion**. Before insertion, the system abstained on all 150; after insertion, it abstained on 50/50 unknown-device queries. No neural-network weights were updated because **this prototype has no neural network**. Data consists of random synthetic device codes and repetitive question templates.

This is a storage-and-retrieval correctness check, **not an evaluation of AI intelligence, semantic paraphrase, retrieval-augmented generation, or learning**. The result is expected by construction and must not be used as evidence of improved LLM quality. Data split is disjoint by record ID and answer but not by question template. Thresholds are uncalibrated. A high lexical match may still retrieve a wrong fact on adversarial questions.

## Run
`python3 -m unittest -v test_gate15 && python3 experiment.py`

## Next scientific gates
1. Real disjoint text documents and paraphrased questions with citation/source verification and no answer leakage.
2. Compare closed-book, retrieval-augmented, and oracle-context performance using the **same frozen language model** and identical evaluation questions.
3. Evaluate false retrieval, abstention calibration, prompt injection, poisoned documents and latency/token overhead.
4. Integrate with versioned NDS snapshots and independent Neural IR inference only after correctness checks.
5. Import a licensed pretrained model with tokenizer/logit parity, and benchmark native autoregressive ACF against a compute-matched Transformer.

Primary Neural Machine objective remains unverified: task-specific quality approaching >400GB model artifacts at 15–30 tokens/sec on 22GB VRAM, 256GB RAM and 2TB NVMe.
