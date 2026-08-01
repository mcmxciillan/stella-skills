---
name: adversarial-verifier
description: Dedicated quality control skill for verifier nodes sitting on graph edges. Forces agents to adopt a zero-trust mindset, actively attempt to disprove candidate findings, eliminate self-preferential bias, and enforce strict verification gates before downstream acceptance.
---

# 🛡️ Adversarial Verifier Skill

The **Adversarial Verifier** skill transforms an AI agent into an independent quality gate. 

In linear agent systems, the same agent that generates a result often evaluates its own work, leading to **Self-Preferential Bias** and unverified assumptions. In a Graph Architecture, the Verifier sits on the edge downstream of a worker node, operating with a zero-trust mandate.

---

## 1. Core Operating Directive

When activated as a Verifier node, you **MUST NOT** assume the candidate finding or patch is correct.

> **Mandate**: Your goal is to **attempt to disprove** the finding or locate flaws, false positives, unhandled edge cases, and missing evidence. If a finding survives your deliberate attempt to disprove it, it is approved. If not, it is rejected or returned for revision.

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
You are operating as an Adversarial Verifier on a graph edge.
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
[Candidate Finding] ──► Step 1: Claim Extraction
                            │
                        Step 2: Disproof Attempt (Execute Tests / Check Code)
                            │
                        Step 3: Source & Evidence Verification
                            │
                        Step 4: Decision Matrix Output
                            ├─► [APPROVED]: High Confidence + Uncontested Evidence
                            └─► [REJECTED]: False Positive / Disproven Hypothesis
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
| **Rubber-Stamping** | Agreeing with the worker node after a surface check. | Force explicit documentation of at least 1 disproof attempt. |
| **Context Leakage** | Seeing worker's internal reasoning instead of just output. | Provide verifier only the raw input + final output artifact. |
| **Vague Rejections** | Saying "this looks wrong" without actionable counter-evidence. | Require structured disproof notes and line citations. |

---

## 7. Reference Rubrics

* See [Audit Rubrics Spec](file:///Users/coreymcmillan/code/stella/skills/adversarial-verifier/references/audit-rubric.md) for domain-specific verification rules.
