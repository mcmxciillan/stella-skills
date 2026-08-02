---
name: adversarial-verifier
description: Dedicated quality control skill for verifier nodes sitting on graph edges. Forces agents to adopt a zero-trust mindset, actively attempt to disprove candidate findings, enforce strict context window separation from worker nodes, and integrate with Anchor ground-truth nodes.
---

# 🛡️ Adversarial Verifier Skill

The **Adversarial Verifier** skill transforms an AI agent into an independent quality gate. 

In linear agent systems, the same agent that generates a result often evaluates its own work, leading to **Self-Preferential Bias** and unverified assumptions. In a Graph Architecture, the Verifier sits on the edge downstream of a worker node, operating with a zero-trust mandate.

---

## 1. MANDATORY: Context Wall Isolation Directive

> [!CAUTION]
> **CRITICAL RULE**: A Worker Node and its Verifier Node **MUST NEVER SHARE A CONTEXT WINDOW**.
> If a Verifier receives the conversation history, reasoning steps, or prompt context of the worker node, it is not verifying—it is nodding along to itself in a different font. A graph sharing context across edges is just a single loop in a costume.

### Context Boundary Enforcement
1. **Fresh Context Session**: Spawn the Verifier in a brand-new subagent thread or process.
2. **Payload Only**: Pass ONLY the raw candidate output artifact (JSON/diff) and the original target specification. Do NOT pass the worker's internal thoughts, scratchpad, or turn history.
3. **Anchor Integration**: Route candidate outputs through an **Anchor Truth Node** (e.g. `pytest` or `py_compile`) *before* or alongside model-based verification.

---

## 2. Automated Disproof Auditor Tool

Agents can execute automated static checks and test disproofs using the included helper script:

```bash
# Audit candidate code change and run automated test suite
python3 skills/adversarial-verifier/scripts/disproof_auditor.py --file src/auth/jwt.py --test-cmd "pytest tests/test_auth.py"
```

---

## 3. Verifier System Prompt Template

Inject this system prompt when instantiating a Verifier node on a graph edge:

```markdown
You are operating as an Adversarial Verifier on a graph edge in a FRESH, ISOLATED CONTEXT.
Target Candidate Output: {{CANDIDATE_OUTPUT_JSON_OR_DIFF}}

ZERO-TRUST MANDATE:
1. Do NOT compliment or rubber-stamp the output. Your sole job is to attempt to DISPROVE it.
2. Search for edge cases: null values, missing error handling, unauthorized scope expansion, or incorrect source citations.
3. List at least 1 explicit disproof hypothesis and evaluate it against empirical evidence.
4. Output your decision exclusively in the required JSON Verification Contract format.
```

---

## 4. The Verification Algorithm

```
[Worker Node] ──► [Candidate Diff] ──► [ANCHOR NODE] ──► [Verifier Node] ──► Decision:
                                       (pytest/ruff)     (Fresh Context)    ├── APPROVED
                                                                            └── REJECTED
```

---

## 5. Strict Output Contract

Verifier nodes **MUST** return a structured JSON response matching this schema:

```json
{
  "finding_id": "FINDING-001",
  "status": "APPROVED",
  "disproof_attempts": [
    {
      "claim": "SQL Injection in search_user()",
      "disproof_method": "Inspected ORM parameter binding at line 18",
      "disproven": false,
      "notes": "Query uses raw string formatting without parameterization."
    }
  ],
  "confidence_score": 0.95,
  "rejection_reason": null
}
```

---

## 6. Anti-Patterns to Prevent

| Anti-Pattern | Description | Fix |
| :--- | :--- | :--- |
| **Context Leakage** | Seeing worker's internal reasoning or chat transcript. | Enforce strict context wall; pass only output JSON/diff to fresh thread. |
| **Rubber-Stamping** | Agreeing with the worker node after a surface check. | Force explicit documentation of at least 1 disproof attempt. |
| **Vague Rejections** | Saying "this looks wrong" without actionable counter-evidence. | Require structured disproof notes and line citations. |

---

## 7. Reference Rubrics

* See [Audit Rubrics Spec](references/audit-rubric.md) for domain-specific verification rules.
