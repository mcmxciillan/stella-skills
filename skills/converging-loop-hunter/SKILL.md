---
name: converging-loop-hunter
description: Iterative discovery and search skill for open-ended graph loops (bug hunts, dependency audits, recursive scans). Enforces loop-until-dry stopping criteria, historical ledger tracking, Graph of Loops cross-monitoring, and 3-way termination rules.
---

# 🔄 Converging Loop Hunter Skill

The **Converging Loop Hunter** skill provides a safe framework for open-ended, iterative agent tasks—such as discovering bugs, scanning uncharted codebase paths, or recursively analyzing external APIs.

---

## 1. Defeating Goodhart's Law: Graph of Loops

A single agent loop tied to one metric (e.g., ticket resolution rate or bug count) will inevitably succumb to **Goodhart's Law**: the agent optimizes for the metric rather than true quality (e.g. closing tickets without solving issues).

### Solution: Cross-Monitoring Multi-Loops
Instead of a isolated single loop, construct a **Graph of Loops** where separate cycles evaluate competing dimensions:

```
[Discovery Loop (Speed/Breadth)] ──► [Candidate Findings]
                 ▲                            │
                 │                            ▼
[Anchor Gate] ◄──┴────────────── [Quality Monitoring Loop]
(pytest/linter)                  (Adversarial Verification)
```

* **Loop A (Discovery)**: Optimizes for finding new candidate items across the codebase.
* **Loop B (Quality Monitor)**: Evaluates findings against correctness, security, and side-effect rubrics in a completely isolated context.
* **Anchor Node**: Runs real test suites to ensure metrics aren't gamed.

---

## 2. The Core Risk: Infinite Rediscovery Loops

When an agent runs an open-ended loop, a common failure mode is **rediscovering the same dead ends** or re-flagging previously rejected items.

### The Dual Ledger System (`ledger_loop.py`)
Every converging loop **MUST** maintain a persistent history ledger containing two distinct sets:
1. `confirmed`: Items discovered and verified as valid.
2. `rejected`: Items discovered but rejected during verification/filtering.

```python
from references.ledger_loop import LedgerEngine, should_terminate_loop

ledger = LedgerEngine(max_token_budget=150000)

# Check if candidate has been seen before
if ledger.is_seen(candidate):
    # Discard candidate immediately; do not re-process or re-verify
    continue

# Record verification outcome
if is_valid:
    ledger.record_confirmed(candidate)
else:
    ledger.record_rejected(candidate)
```

---

## 3. Mandatory 3-Way Termination Rule

In production, an iterative loop **MUST** enforce all three stopping conditions simultaneously. Relying on any single condition is a failure trap.

```python
done, reason = should_terminate_loop(
    iteration=curr_iter,
    max_iterations=10,
    consecutive_dry=dry_count,
    dry_threshold=2,
    ledger=ledger
)

if done:
    print(f"Stopping Loop: {reason}")
    break
```

1. **Dry Threshold Met ($K=2$)**: $K$ consecutive iterations yield zero new valid candidates.
2. **Max Iterations Cap**: Hard ceiling on loop iterations (e.g. 10 rounds).
3. **Token/Cost Budget Limit**: Cumulative token/cost ceiling tracked in `ledger_loop.py`.

---

## 4. Checklist for Converging Loops

- [ ] Is every candidate hashed and checked against both confirmed AND rejected ledgers?
- [ ] Are all 3 stopping conditions active (dry threshold + max iterations + token budget)?
- [ ] Is the loop cross-monitored by an independent verifier loop to prevent metric gaming?
