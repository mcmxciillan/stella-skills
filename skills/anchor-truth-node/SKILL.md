---
name: anchor-truth-node
description: Skill for establishing immutable, non-negotiable ground-truth nodes (Anchors) in graph topologies. Anchors sit at key graph junctions to execute deterministic test runners, linter passes, or frozen rule checks that AI agents cannot argue with, negotiate, or optimize away.
---

# ⚓ Anchor Truth Node Skill

> **"Topology alone does not buy truth. Anchors are nodes that cannot be argued with."**

In complex agent graphs, AI optimization nodes may attempt to game metrics, soften validation criteria, or argue away test failures to achieve a high "success score". 

The **Anchor Truth Node** skill introduces **immutable ground-truth gates** into your graph topology. An Anchor is a node powered by pure deterministic execution (compilers, test runners, linter suites, cryptographic checks) that returns a binary PASS/FAIL result.

---

## 1. Why Topology Needs Anchors

1. **Defeating Goodhart's Law**: An optimizer agent given the metric "fix all reported bugs" might weaken assertions or delete failing unit tests to make the metric go green. An Anchor Node freezes unit test rules so they cannot be mutated.
2. **Eliminating Hallucinated Verifications**: Model-based verifiers can be persuaded by clever explanations. An Anchor Node runs real shell commands (`pytest`, `py_compile`, `cargo check`) and relies solely on empirical exit codes.
3. **Non-Negotiable Gates**: No matter how convincing an upstream agent's output is, if the Anchor Node returns `status: "FAIL"`, downstream nodes are blocked.

---

## 2. Core Operating Directive

When designing or executing a graph containing an Anchor Node:

* **Rule 1 (Zero Model Reasoning)**: Anchor Nodes do NOT use LLMs. They execute pure code / shell processes.
* **Rule 2 (Immunity to Prompts)**: Upstream prompt text cannot alter the execution parameters or assertions of an Anchor Node.
* **Rule 3 (Binary Output)**: An Anchor Node returns `PASS` or `FAIL`. There is no "partial pass" or "conditional approval".

---

## 3. Executable Anchor Runner Tool

Agents can execute deterministic anchor checks using the included runner:

```bash
# Run an immutable test suite anchor check
python3 skills/anchor-truth-node/scripts/anchor_runner.py --cmd "pytest tests/unit/"

# Run a compiler & linter anchor check
python3 skills/anchor-truth-node/scripts/anchor_runner.py --cmd "python3 -m py_compile src/main.py"
```

---

## 4. Graph Topology Placement

Anchor Nodes should be placed on critical graph edges:

```
[Worker Node] ──► [Candidate Diff] ──► [ANCHOR NODE] ──► [Adversarial Verifier] ──► [Synthesizer]
                                       (pytest / ruff)       (Zero-Trust Model)
                                              │
                                        Exit Code != 0
                                              │
                                              ▼
                                      [BLOCK DOWNSTREAM]
```

---

## 5. Checklist for Anchor Truth Nodes

- [ ] Is the Anchor Node powered by a deterministic shell process or code validator (not an LLM)?
- [ ] Are test assertions and linter rules frozen against modification?
- [ ] Does a non-zero exit code immediately halt or reject downstream progression?
