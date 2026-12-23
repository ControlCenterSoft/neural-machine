# Neural Machine — Gate 17: Evaluation Harness (not pretrained-model import)
Date: 2026-12-23. **14/14 local Python tests passed** after fixing a decimal-number extraction bug: the first test run had 13/14 because a regex incorrectly truncated "7.4 bar" to "7". Corrected to match the full line.

## Four evaluation modes
Closed-book, lexical retrieved document, oracle (correct) document, distractor (irrelevant) document. Each reports exact-match accuracy, abstention rate, source accuracy, individual predictions and model-call latency.

## Smoke-test result
4 original synthetic question/document pairs. The **deterministic extractor, NOT an LLM**, achieves: closed 0%, retrieved 100%, oracle 100%, distractor 0%. All four cases are handcrafted, and oracle documents explicitly include "Answer: ..." markers. These figures are engineering smoke tests, not scientific evidence of language understanding or ACF quality. Lexical retrieval searches the fixture documents and can leak the answer; it is not an independent external corpus.

## Reproduce
`cd research/gate17 && python3 -m unittest -v test_eval && python3 eval.py --out results.json`
No third-party Python dependencies.

## Next mandatory gate
1. Obtain a real permissively licensed small pretrained model, document license and hash, and verify tokenizer/logit parity.
2. Implement a frozen-model adapter for this harness and run on independent human-authored documents without answer markers; include retrieval failures, wrong answers and prompt-injection tests.
3. Build a compute-matched native autoregressive ACF comparison with honest quality and latency metrics.
4. Profile physical GPU/CPU/RAM/NVMe on authorized host. 22GB VRAM / 256GB RAM / 2TB NVMe and 15–30 tokens/sec and >400GB-artifact-quality remain unverified.

**No pretrained model downloaded, imported or evaluated in this gate.**
