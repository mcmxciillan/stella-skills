---
name: converging-loop-hunter
description: Iterative discovery and search skill for open-ended graph loops (bug hunts, dependency audits, recursive scans). Enforces loop-until-dry stopping criteria, historical ledger tracking, and prevents infinite rediscovery loops.
---

# 🔄 Converging Loop Hunter Skill

The **Converging Loop Hunter** skill provides a safe framework for open-ended, iterative agent tasks—such as discovering bugs, scanning uncharted codebase paths, or recursively analyzing external APIs.

---

## 1. The Core Risk: Infinite Rediscovery Loops

When an agent runs an open-ended loop, a common failure mode is **rediscovering the same dead ends** or re-flagging previously rejected items. This consumes unbounded API budget and causes infinite execution loops.

### The Fix: Dual Ledger System (`ledger_loop.py`)
Every converging loop **MUST** maintain a persistent history ledger containing two distinct sets:
1. `confirmed`: Items discovered and verified as valid.
2. `rejected`: Items discovered but rejected during verification/filtering.

Use the built-in ledger engine ([`references/ledger_loop.py`](file:///Users/coreymcmillan/code/stella/skills/converging-loop-hunter/references/ledger_loop.py)):

```python
from references.ledger_loop import LedgerEngine

ledger = LedgerEngine()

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

```
       Candidate Item
             │
   Is item in Ledger?
     ├── YES ──► DISCARD (Skip processing)
     └── NO  ──► Process Item ──► Output Result ──► Record in Ledger
```

---

## 2. Loop-Until-Dry Algorithm

The loop must run iteratively until no new valid findings are uncovered across $K$ consecutive attempts.

```python
def run_converging_loop(max_iterations=10, dry_threshold=2):
    ledger = LedgerEngine()
    consecutive_dry_rounds = 0
    iteration = 0

    while iteration < max_iterations and consecutive_dry_rounds < dry_threshold:
        iteration += 1
        raw_candidates = run_discovery_agent(iteration)
        
        # Filter out anything seen before in ledger
        new_candidates = [c for c in raw_candidates if not ledger.is_seen(c)]
        
        if not new_candidates:
            consecutive_dry_rounds += 1
            continue
            
        consecutive_dry_rounds = 0  # Reset dry counter on new discovery
        
        for cand in new_candidates:
            if verify_candidate(cand):
                ledger.record_confirmed(cand)
            else:
                ledger.record_rejected(cand)
```

---

## 3. Exit Condition Rules

1. **Dry Threshold Met**: $K$ consecutive iterations yield zero new candidates.
2. **Iteration Hard Cap**: Hard limit on total loop cycles (e.g. `max_iterations = 10`).
3. **Token/Budget Cap**: Total cumulative token spend limit for the loop sub-graph.

---

## 4. Checklist for Converging Loops

- [ ] Is every candidate hashed and checked against both confirmed AND rejected ledgers?
- [ ] Is there a hard `max_iterations` cap set?
- [ ] Is the `dry_threshold` configured (e.g. 2 empty rounds to confirm exhaustion)?
- [ ] Are new candidates routed through an adversarial verifier before being added to `confirmed`?
