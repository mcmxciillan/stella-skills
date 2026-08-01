---
name: graph-orchestrator
description: Master architectural skill for AI agents to design, orchestrate, and optimize multi-agent graph topologies instead of linear chains. Use when decomposing complex tasks, structuring subagent workflows, setting barriers, configuring model tiering, avoiding false edges, or optimizing latency and cost.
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

### B. Eliminating Context Window Failures
Linear chains inside a single long context suffer from three fundamental breakdown patterns. Graph architecture eliminates them:
1. **Agentic Laziness** $\rightarrow$ Solved by bounding each node's scope into dedicated, clean contexts.
2. **Self-Preferential Bias** $\rightarrow$ Solved by routing outputs to independent Verifier nodes.
3. **Goal Drift** $\rightarrow$ Solved by short-lived node contexts that consume original constraints without token-summarization degradation.

---

## 2. Manifest Validation Tool

Agents can validate declarative graph manifests for false edges and unneeded barriers using the built-in runner tool:

```bash
python3 skills/graph-orchestrator/scripts/graph_runner.py --manifest skills/graph-orchestrator/examples/manifest_template.json
```

---

## 3. Topology Selection Guide

When decomposing a complex task, choose from the following six core graph topologies:

```
1. FAN-OUT                     2. DIAMOND (Fan-Out + Synthesize)
   [Input]                         [Input]
   ├─► [Node A]                   ├─► [Worker 1] ──┐
   ├─► [Node B]                   ├─► [Worker 2] ──┼─► [Deterministic Reduce] ─► [Synthesizer]
   └─► [Node C]                   └─► [Worker 3] ──┘

3. ROUTER                      4. ADVERSARIAL VERIFIER
   [Input] ─► [Router Code]       [Worker Node] ─► [Candidate Result] ─► [Verifier Node] ──► [Accept/Reject]
              ├─► [Branch A]
              └─► [Branch B]

5. CONVERGING LOOP             6. TOURNAMENT
   [Discovery Node] ◄──┐          [Candidates] ──► [Pairwise Judge] ──► [Winner]
          │            │
          ▼            │ (If new items found)
   [Ledger Dedupe] ────┘
```

### Topology Decision Matrix

| Task Characteristics | Recommended Topology | Key Design Requirement |
| :--- | :--- | :--- |
| $N$ independent files, items, or endpoints to analyze | **Fan-Out** | Graceful error isolation (failures resolve to empty results, not crashes). |
| Parallel extraction/analysis needing a single final report | **Diamond** | Fan-out $\rightarrow$ Deterministic Code Reduction (free) $\rightarrow$ Top-tier Synthesizer agent. |
| Conditional workflows based on input type or payload size | **Router** | Classification judgment can be LLM; actual branch routing must be deterministic code. |
| Critical findings, security claims, or code changes | **Adversarial Verifier** | Verifier node must attempt to *disprove* findings before passing downstream. |
| Open-ended discovery (bug hunting, dependency mapping) | **Converging Loop** | "Loop-until-dry" exit condition + ledger of *all* seen items (accepted & rejected). |
| Naming, ranking, or qualitative selection | **Tournament / Generate & Filter** | Pairwise comparative judging rather than absolute numerical scoring. |

---

## 4. Cost & Latency Optimization Rules

### Rule 1: Streaming over Synchronization Barriers
* **Barrier**: A point where downstream execution waits for *all* upstream parallel nodes to finish.
* **Streaming**: Items flow independently through pipeline stages as soon as their individual node finishes.
* **Directive**: Default to streaming. Only use a barrier when a stage genuinely requires the global dataset (e.g., cross-set deduplication or global ranking).

### Rule 2: Model Tiering
Do not run every node on the session's default high-capacity model.
* **Fast/Cheaper Models**: Bounded extraction, single-file analysis, classification, formatting.
* **Top-Tier Models**: Complex synthesis, adversarial verification, adjudication of disputed findings.

### Rule 3: Zero-LLM-Cost Plumbing (Deterministic Reduction)
Never use an LLM node to perform operations that plain code can do deterministically:
* Flattening arrays
* Deduplicating exact string keys
* Filtering out null/empty node results
* Sorting by numeric metrics

---

## 5. Graph Execution Checklist

Before dispatching an agent graph, verify:
- [ ] Have all "false edges" (sequential waits without data dependency) been removed?
- [ ] Do all parallel nodes have bounded inputs and JSON schema outputs?
- [ ] Are file-writing nodes isolated in separate workspaces/worktrees?
- [ ] Is every verification node explicitly instructed to attempt disproof?
- [ ] Does any iterative loop track both accepted and rejected items in a global ledger?
- [ ] Is model tiering explicitly declared per node?

---

## 6. Reference Documentation

For detailed specs and templates, read the subdocs in `references/`:
* [Topologies Spec](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/references/topologies.md)
* [Diagnostic & Audit Checklist](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/references/diagnostic-checklist.md)
* [Workflow Manifest Example](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/examples/manifest_template.json)
