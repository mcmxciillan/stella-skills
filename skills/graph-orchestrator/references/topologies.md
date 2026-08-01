# Deep Dive: The 6 Core Graph Engineering Topologies

This reference document outlines the visual structure, data flows, implementation mechanics, and trade-offs for the 6 core graph topologies used in multi-agent systems.

---

## 1. Fan-Out (Parallel Execution)

### Architecture
```
                     ┌──► [Worker Node 1] ──► Result 1
                     │
[Task Input] ────────┼──► [Worker Node 2] ──► Result 2
                     │
                     └──► [Worker Node 3] ──► Result 3
```

### When to Use
* Batch scanning $N$ independent files or modules.
* Querying $N$ separate APIs or information sources simultaneously.
* Running test suites across independent test targets.

### Key Implementation Rules
* **Failure Isolation**: Wrap each worker execution in an exception handler that returns `{ "status": "error", "items": [] }` rather than crashing the batch.
* **Bounded Scope**: Provide each worker only the context relevant to its sub-task.

---

## 2. Fan-In Barrier & The Diamond Pattern

### Architecture
```
                         ┌──► [Worker Node 1] ──┐
                         │                      │
[Input Payload] ─────────┼──► [Worker Node 2] ──┼──► [Deterministic Code] ──► [Synthesizer Node]
                         │                      │    (Dedupe & Flatten)       (Top-Tier Model)
                         └──► [Worker Node 3] ──┘
```

### Mechanics
1. **Fan-Out Stage**: Workers execute in parallel on cheap models.
2. **Barrier & Code Reduction**: Execution halts until all workers complete (or timeout). A deterministic code function flattens array outputs and strips empty/failed results. No LLM tokens are used here.
3. **Synthesis Stage**: A high-capacity agent receives the clean, compressed dataset and produces the final synthesized output (report, diff, summary).

---

## 3. Router (Classify and Act)

### Architecture
```
                                ┌──► [Path A: Fast Patch Handler]
                                │
[Incoming Task] ──► [Router] ───┼──► [Path B: Deep Audit Sub-graph]
                                │
                                └──► [Path C: Rejection / Fallback]
```

### Mechanics
* **Classifier Agent**: A lightweight LLM node inspects the incoming task and assigns a routing label (e.g. `complexity: low`, `category: security`).
* **Deterministic Dispatch**: Pure code evaluates the routing label and triggers the appropriate downstream sub-graph.

---

## 4. Adversarial Verification

### Architecture
```
[Worker Node] ──► [Draft Finding] ──► [Verifier Node] ──► Decision:
                                      (Zero-Trust)       ├── Accept ──► [Output]
                                                         └── Reject ──► [Feedback Loop]
```

### Mechanics
* The **Verifier Node** must be isolated from the Worker Node.
* The system prompt for the Verifier **must explicitly instruct it to attempt disproof**:
  > *"Assume the provided finding is a false positive. Your sole objective is to find evidence contradicting it or proving it invalid."*

---

## 5. Converging Cycles (Loop-Until-Done)

### Architecture
```
[Discovery Agent] ──► [New Findings] ──► [Ledger Deduplication] ──► [Check Stop Condition]
       ▲                                 (Against All Historical)          │
       │                                                                   ├─► Clean / Dry ──► [Finish]
       └───────────────────────────────────────────────────────────────────┴─► New Items Found
```

### Mechanics
* **Global Ledger**: Maintains two lists: `confirmed_items` and `rejected_items`.
* **Deduplication Check**: Every candidate finding is checked against both lists before triggering another cycle.
* **Stop Criteria**: Loop terminates when $K$ consecutive iterations yield zero new findings (Loop-Until-Dry).

---

## 6. Tournament & Generate-and-Filter

### Architecture
```
[Generate N Candidates] ──► [Filter by Hard Constraints] ──► [Pairwise Matches] ──► [Winner]
```

### Mechanics
* Instead of asking an agent to pick the "best" candidate from a list of 10, run pairwise comparisons: Candidate A vs. Candidate B.
* Reduces absolute scoring drift and provides clear comparative rationale.
