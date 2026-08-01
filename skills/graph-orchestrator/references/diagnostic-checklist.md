# Graph Engineering Diagnostic & Audit Checklist

Use this checklist during graph design and before executing multi-agent workflows.

---

## 1. False Edge Audit

- [ ] **Data Dependency Check**: For every arrow connecting Node A to Node B, can you identify the exact JSON key or string variable passed from A to B?
- [ ] **Unnecessary Sequential Waits**: Are there consecutive steps where Step 2 does not use Step 1's output? If yes, disconnect them and move Step 2 into a parallel Fan-Out branch.

---

## 2. Latency & Barrier Audit

- [ ] **Barrier Necessity**: Is there an `await_all()` or barrier point in the pipeline? Does the downstream node truly require the *entire* collection of upstream results at once?
- [ ] **Streaming Capability**: Can items stream independently to downstream nodes (e.g. `Node A(item) -> Node B(item)`) instead of waiting for the full batch?

---

## 3. Cost & Model Tiering Audit

- [ ] **Plumbing Tax**: Are any LLM nodes being used for array operations, sorting, JSON filtering, or key extraction that pure JavaScript/Python code can perform deterministically?
- [ ] **Tiered Allocation**:
  - Worker/Extractor nodes: Fast/light model tier
  - Synthesizer/Verifier nodes: High-reasoning model tier

---

## 4. Quality & Context Integrity Audit

- [ ] **Self-Review Prevention**: Does any node evaluate its own generated output? If yes, route the output to a separate Verifier node.
- [ ] **Scope Bounding**: Is each worker's prompt constrained to a single file, function, or sub-problem to prevent Agentic Laziness?
- [ ] **Loop Safeguards**: If the graph contains a cycle:
  - Is there a hard max-iteration cap?
  - Does the ledger track previously rejected candidates to avoid infinite rediscovery?
