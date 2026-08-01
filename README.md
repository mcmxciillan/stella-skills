```text
                                   /\
                                  /  \
                                 / || \
                         \      /  ||  \      /
                          \    /   ||   \    /
                           \  /    ||    \  /
                            \/     ||     \/
                            /\   .----.   /\
                ===========+===(  (  )   )===+===========
                            \/   '----'   \/
                            /\     ||     /\
                           /  \    ||    /  \
                          /    \   ||   /    \
                         /      \  ||  /      \
                                 \ || /
                                  \  /
                                   \/

               S T A R   O F   I S H T A R   A R C H I T E C T U R E

  ____ ____    _    ____  _   _   _____ _   _  ____ _____ _   _ _____ _____ ____ _____ _   _  ____
 / ___|  _ \  / \  |  _ \| | | | | ____| \ | |/ ___|_   _| \ | | ____| ____|  _ \_   _| \ | |/ ___|
| |  _| |_) |/ _ \ | |_) | |_| | |  _| |  \| | |  _  | | |  \| |  _| |  _| | |_) || | |  \| | |  _
| |_| |  _ <| ___ \|  __/|  _  | | |___| |\  | |_| | | | | |\  | |___| |___|  _ < | | | |\  | |_| |
 \____|_| \_\_/   \_\_|   |_| |_| |_____|_| \_|\____| |_| |_| \_|_____|_____|_| \_\|_| |_| \_|\____|

                        S K I L L   S U I T E   &   U S E R   G U I D E
```

# 🕸️ Graph Engineering Agent Skill Suite

> **"A prompter asks a question. An architect draws a graph."**

Welcome to the **Graph Engineering Agent Skill Suite**—a production-ready, open-source library of downloadable **Agent Skills** designed to equip AI agents (Claude Code, Antigravity, AutoGen, LangGraph, custom SDKs) with the principles of **Graph Engineering**.

This repository serves as both a **reusable skill package** for your AI agents and a **comprehensive User Guide** for developers building high-performance, cost-effective multi-agent systems.

---

## 📖 Table of Contents
- [1. Why Graph Engineering?](#1-why-graph-engineering)
- [2. The 3 Context Breakdown Modes](#2-the-3-context-breakdown-modes)
- [3. Core Architecture: Nodes, Edges, and Topologies](#3-core-architecture-nodes-edges-and-topologies)
- [4. Quickstart & Installation](#4-quickstart--installation)
- [5. Skill Sitemap & Reference Guide](#5-skill-sitemap--reference-guide)
- [6. Executable CLI Tooling](#6-executable-cli-tooling)
- [7. Real-World Workflow Recipes](#7-real-world-workflow-recipes)
- [8. Diagnostic Checklist](#8-diagnostic-checklist)

---

## 1. Why Graph Engineering?

Most multi-step AI agent workflows are built as **linear chains**: *step 1 $\rightarrow$ step 2 $\rightarrow$ step 3*. Each step waits for the preceding step to complete inside one long context window.

```
❌ LINEAR CHAIN (Slow, Fragile, Unfocused)
[Step 1: Read Code] ──► [Step 2: Find Bugs] ──► [Step 3: Self-Review] ──► [Step 4: Write Report]
```

### The Graph Engineering Alternative
Instead of linear chains, **Graph Engineering** structures agent workflows as **directed graphs**. Independent tasks run concurrently, results stream asynchronously, and steps converge only where true data dependencies exist.

```
✅ GRAPH TOPOLOGY (Fast, Parallel, Zero-Trust Verified)
                      ┌──► [Worker 1 (src/auth.py)] ──┐
                      │                               │
[Task Input] ─────────┼──► [Worker 2 (src/api.py)]  ──┼──► [Deterministic Reduce] ──► [Adversarial Verifier] ──► [Synthesizer]
                      │                               │    (Free Plain Code)           (Zero-Trust Model)
                      └──► [Worker 3 (src/db.py)]   ──┘
```

---

## 2. The 3 Context Breakdown Modes

When a single agent operates over many turns in one context window, performance degrades in three well-documented ways. Graph Engineering solves all three:

| Failure Mode | Description | Graph Engineering Fix |
| :--- | :--- | :--- |
| **Agentic Laziness** | The agent stops early and falsely claims victory on multi-part tasks (e.g. checking 35/50 items). | **Scope Bounding**: Split tasks into dedicated subagents running in clean contexts ([`parallel-fanout-worker`](skills/parallel-fanout-worker/SKILL.md)). |
| **Self-Preferential Bias** | The agent favors and rubber-stamps its own previously generated outputs. | **Adversarial Verification**: Route candidate outputs to an independent Verifier node instructed to attempt disproof ([`adversarial-verifier`](skills/adversarial-verifier/SKILL.md)). |
| **Goal Drift** | Instruction fidelity and edge-case constraints degrade over long conversations. | **Short-Lived Contexts**: Workers receive fresh, focused prompts containing only relevant constraints. |

---

## 3. Core Architecture: Nodes, Edges, and Topologies

### Core Definitions
* **Node**: A bounded unit of work assigned to an agent or function with strict input contracts and validated JSON outputs.
* **Edge**: A true data dependency where specific output from Node A is required for Node B.
  > [!IMPORTANT]
  > **False Edges**: Order alone is *not* an edge. Prompt proximity is *not* an edge. If Node B does not consume Node A's data, run them in parallel!

### The 6 Core Topologies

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

---

## 4. Quickstart & Installation

### Option A: Install for Google Antigravity / Claude Code
Copy the `skills/` directory directly into your global or project skills directory:

```bash
# Copy into local project skills directory
cp -r skills/ /path/to/your/project/skills/

# Or copy into global Antigravity / Claude CLI skills directory
cp -r skills/* ~/.gemini/antigravity-cli/skills/
```

### Option B: Prompting Your Agent directly
Reference a specific skill file when initiating a task with your AI assistant:

```markdown
"Act as a Graph Architect following skills/graph-orchestrator/SKILL.md. 
Decompose the codebase refactoring task into a parallel Fan-Out with Git Worktree isolation."
```

---

## 5. Skill Sitemap & Reference Guide

This repository contains 5 specialized skills:

### 🕸️ 1. [`skills/graph-orchestrator`](skills/graph-orchestrator/SKILL.md)
* **Role**: Master Architect Skill.
* **Features**: Task decomposition, topology selection, model tiering (cheaper models for workers, top-tier for synthesis), and barrier vs streaming latency optimization.
* **Subdocs**:
  * [Topologies Reference Spec](skills/graph-orchestrator/references/topologies.md)
  * [Diagnostic Checklist](skills/graph-orchestrator/references/diagnostic-checklist.md)
  * [Workflow Manifest Schema](skills/graph-orchestrator/examples/manifest_template.json)

---

### 🛡️ 2. [`skills/adversarial-verifier`](skills/adversarial-verifier/SKILL.md)
* **Role**: Zero-Trust Quality Control.
* **Features**: Edge-level verification, active disproof attempts, disproof hypothesis logging, zero-trust system prompts.
* **Subdocs & Tools**:
  * [`disproof_auditor.py`](skills/adversarial-verifier/scripts/disproof_auditor.py) (CLI static & test verifier)
  * [Domain Audit Rubrics](skills/adversarial-verifier/references/audit-rubric.md)

---

### ⚡ 3. [`skills/parallel-fanout-worker`](skills/parallel-fanout-worker/SKILL.md)
* **Role**: Parallel Execution & Isolation.
* **Features**: Git worktree workspace isolation, fault-tolerant fallback payloads, zero-LLM-cost deterministic reduction.
* **Subdocs & Tools**:
  * [`isolate_worktree.py`](skills/parallel-fanout-worker/scripts/isolate_worktree.py) (Worktree manager CLI)
  * [JSON Output Contract Schema](skills/parallel-fanout-worker/references/output-contract-schema.json)

---

### 🔄 4. [`skills/converging-loop-hunter`](skills/converging-loop-hunter/SKILL.md)
* **Role**: Iterative Discovery & Bug Hunting.
* **Features**: "Loop-until-dry" stopping criteria, persistent dual ledger tracking (`confirmed` + `rejected`) to eliminate infinite loops.
* **Subdocs & Tools**:
  * [`ledger_loop.py`](skills/converging-loop-hunter/references/ledger_loop.py) (History ledger engine)

---

### 🏆 5. [`skills/tournament-adjudicator`](skills/tournament-adjudicator/SKILL.md)
* **Role**: Comparative Candidate Selection.
* **Features**: Pairwise knockout brackets, generate-and-filter rubrics, elimination of absolute score inflation.
* **Subdocs & Tools**:
  * [`tournament_runner.py`](skills/tournament-adjudicator/references/tournament_runner.py) (Bracket engine)

---

## 6. Executable CLI Tooling

This package includes executable CLI tools that agents or developers can run directly:

```bash
# 1. Validate a Graph Workflow Manifest for false edges & barriers
python3 skills/graph-orchestrator/scripts/graph_runner.py --manifest skills/graph-orchestrator/examples/manifest_template.json

# 2. Create a temporary Git worktree for parallel file editing
WORKTREE=$(python3 skills/parallel-fanout-worker/scripts/isolate_worktree.py create --repo . --node-id worker_01)
# ... perform work inside $WORKTREE ...
python3 skills/parallel-fanout-worker/scripts/isolate_worktree.py remove --worktree "$WORKTREE"

# 3. Perform automated disproof auditing on candidate code
python3 skills/adversarial-verifier/scripts/disproof_auditor.py --file src/auth/jwt.py --test-cmd "pytest"
```

---

## 7. Real-World Workflow Recipes

### Recipe 1: Parallel Code Audit (The Diamond)
1. **Fan-Out**: Spin up 1 worker per file on a fast model tier (`parallel-fanout-worker`).
2. **Reduce**: Use pure Python/JS code to flatten and deduplicate issues (Zero LLM cost).
3. **Verify**: Pass candidate findings to an `adversarial-verifier` node instructed to attempt disproof.
4. **Synthesize**: Pass approved findings to a top-tier Synthesizer node to format the report.

### Recipe 2: Open-Ended Bug Hunting (Converging Loop)
1. **Discovery Node**: Search codebase for vulnerability candidates.
2. **Ledger Check**: Filter out candidate hashes already present in `confirmed` or `rejected` sets in `ledger_loop.py`.
3. **Verify**: Pass new candidates to `adversarial-verifier`.
4. **Iterate**: Loop until $K=2$ consecutive rounds yield zero new candidates (Loop-Until-Dry).

---

## 8. Diagnostic Checklist

Before running any agent graph, verify:
- [ ] **False Edges**: Are any sequential steps waiting on a previous step whose output they do not consume?
- [ ] **LLM Plumbing Tax**: Are you using plain code (not LLM nodes) for array flattening, deduplication, and JSON parsing?
- [ ] **Workspace Isolation**: Are parallel file-writing workers running in isolated Git worktrees?
- [ ] **Zero-Trust Verifiers**: Is every verifier node explicitly instructed to attempt disproof?
- [ ] **Ledger Tracking**: Are loop candidates checked against both `confirmed` AND `rejected` historical lists?

---

## 📄 License
MIT License. Free to use, modify, and distribute for all AI agent frameworks.
