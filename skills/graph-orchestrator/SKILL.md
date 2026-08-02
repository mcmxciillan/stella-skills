---
name: graph-orchestrator
description: Master architectural skill for AI agents to design, orchestrate, and optimize multi-agent graph topologies instead of linear chains. Use when decomposing complex tasks, structuring subagent workflows, setting barriers, configuring model tiering, integrating Anchor nodes, avoiding false edges, or optimizing latency and cost.
---

# 🕸️ Graph Orchestrator Skill

> **"A prompter asks a question. An architect draws a graph."**

This skill equips an AI agent to act as a **Graph Architect**. Instead of running multi-step tasks as sequential, unbranching chains ("step 1, then step 2, then step 3"), the agent designs workflows as **directed graphs** where independent tasks run in parallel, results stream asynchronously, and convergence happens only at explicit data dependencies.

---

## 1. Core Principles of Graph Engineering

### A. Nodes vs. Edges
* **Node**: A single, bounded unit of work assigned to an agent or function with strict input contracts and validated structured output shapes.
* **Edge**: A true data dependency where a specific piece of data produced by Node A is required for Node B to operate.
  * **Rule**: Order alone is *not* an edge. Proximity in a prompt is *not* an edge. If Node B does not consume data produced by Node A, they must run concurrently.

### B. Anchor Nodes (Ground Truth)
* **Anchor**: A non-negotiable execution gate (linter, test suite, compiler) powered by pure code (no LLM reasoning) that returns binary PASS/FAIL results. Anchors ensure topology alone isn't tricked by clever prompts or metric gaming.

### C. Context Wall Isolation
* Verifiers sitting on edges **MUST NOT** share context windows with upstream workers. Passing conversation transcripts into a verifier degrades it into a single loop in a costume.

---

## 2. Manifest Validation Tool

Agents can validate declarative graph manifests for false edges, context walls, anchor nodes, and streaming modes using the runner tool:

```bash
python3 skills/graph-orchestrator/scripts/graph_runner.py --manifest skills/graph-orchestrator/examples/manifest_template.json --mode pipeline
```

---

## 3. Topology Selection Guide

```
1. FAN-OUT                     2. DIAMOND (Fan-Out + Synthesize)
   [Input]                         [Input]
   ├─► [Node A]                   ├─► [Worker 1] ──┐
   ├─► [Node B]                   ├─► [Worker 2] ──┼─► [Deterministic Reduce] ─► [Synthesizer]
   └─► [Node C]                   └─► [Worker 3] ──┘

3. ROUTER                      4. ADVERSARIAL VERIFIER WITH ANCHOR
   [Input] ─► [Router Code]       [Worker Node] ─► [Candidate] ─► [ANCHOR] ─► [Verifier] ──► [Accept/Reject]
              ├─► [Branch A]                                      (pytest)     (Fresh Context)
              └─► [Branch B]

5. CONVERGING LOOP             6. TOURNAMENT
   [Discovery Node] ◄──┐          [Candidates] ──► [Pairwise Judge] ──► [Winner]
          │            │
          ▼            │ (If new items found)
   [Ledger Dedupe] ────┘
```

---

## 4. Cost & Latency Optimization Rules

### Rule 1: Pipeline Streaming (`pipeline()`) vs Synchronization Barriers (`parallel()`)
* **`parallel()` Barrier**: Downstream execution waits for *all* upstream parallel nodes to finish. If 9 workers finish in 2s and 1 worker takes 20s, everything waits 20s.
* **`pipeline()` Streaming**: Each item streams independently through stages as soon as its upstream node finishes. Fast items finish early without idling.
* **Directive**: Default to `pipeline()` streaming. Use a barrier only for global dataset operations (cross-set deduplication or ranking).

### Rule 2: Model Tiering
* **Fast/Cheaper Models**: Bounded extraction, single-file analysis, classification, formatting.
* **Top-Tier Models**: Complex synthesis, adversarial verification, adjudication of disputed findings.

### Rule 3: Zero-LLM-Cost Plumbing (Deterministic Reduction)
Never use an LLM node for operations that plain code can do deterministically (flattening arrays, deduping string keys, sorting).

---

## 5. Graph Execution Checklist

Before dispatching an agent graph, verify:
- [ ] Have all "false edges" (sequential waits without data dependency) been removed?
- [ ] Do all parallel nodes have bounded inputs and JSON schema outputs?
- [ ] Are Anchor Truth Nodes (un-optimizable test/compiler gates) placed on critical edges?
- [ ] Is Context Wall Isolation enforced between worker nodes and verifier nodes?
- [ ] Are all 3 stopping conditions (dry threshold + max iterations + token budget) configured for iterative loops?
- [ ] Is model tiering explicitly declared per node?

---

## 6. Reference Documentation

* [Topologies Spec](references/topologies.md)
* [Diagnostic & Audit Checklist](references/diagnostic-checklist.md)
* [Workflow Manifest Example](examples/manifest_template.json)
