# Neural Machine — Gate 08: Typed Neural IR v0.1
Date: 2026-12-23. Local isolated NumPy CPU reference implementation: 12/12 tests passed. This is a **minimal typed DAG interpreter**, not a GPU runtime, full Transformer importer or novel LLM.

## Implemented
- TensorSpec with explicit fixed positive shapes and FP32 dtype.
- Nodes with declared dependencies, supported ops and output spec.
- Topologically ordered validation; rejects missing/forward references and duplicate names.
- Ops: add, 2D matmul, ReLU, softmax, LayerNorm (without affine weights), GELU.
- Input shape/dtype checks, nonfinite output rejection and output selection.

## Limitations
No serialization/versioning, symbolic shapes, broadcasting, attention, embeddings, KV-cache, device placement, GPU, memory transfer or autograd. This cannot yet run full TinyGPT and does not demonstrate improved tokens/sec. Its Python/NumPy runtime may be slower than optimized PyTorch. The public source is a compact reference implementation; tests verify its documented contracts.

## Next acceptance gates
1. Add immutable, versioned JSON graph schema with strict validation and tensor references.
2. Extend operations to support TinyGPT (embedding, transpose, reshape, masked attention, affine norm, linear).
3. Reproduce trained TinyGPT logits through the typed IR against PyTorch and Gate07 NumPy executor.
4. Import a permissively licensed pretrained external model; preserve tokenizer and logits.
5. Introduce device/cost annotations and GPU backend only after numerical parity.
6. Independently evaluate ACF vs tuned Transformer with matched training compute and real language.
7. Keep the 22GB GPU / 256GB RAM / 2TB NVMe and 15–30 tokens/sec target as **unverified**.

## Reproduction
`cd research/gate08 && python -m unittest -v test_ir`; requires NumPy. Do not treat 12 unit tests as GPU or LLM benchmark evidence.
