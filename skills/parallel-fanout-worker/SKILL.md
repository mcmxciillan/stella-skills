---
name: parallel-fanout-worker
description: Execution skill for parallel worker nodes in graph topologies. Enforces workspace isolation (worktrees), fault-tolerant batch processing, strict JSON output contracts, and zero-LLM-cost deterministic reduction.
---

# ⚡ Parallel Fan-Out Worker Skill

The **Parallel Fan-Out Worker** skill governs subagent nodes running in parallel across a fan-out topology. It ensures that parallel executions remain isolated, handle failures gracefully, adhere to strict data contracts, and integrate seamlessly with deterministic reduction pipelines.

---

## 1. Core Directives for Parallel Workers

### A. Workspace Isolation
When parallel worker nodes write or edit files in a repository:
* **Requirement**: Each worker MUST run in an isolated environment (e.g. Git worktree, separate subdirectory, or temporary isolated workspace).
* **Collision Prevention**: Never allow multiple concurrent workers to edit files in the same working tree simultaneously.

### B. Fault Tolerance & Fallback Strategy
* Parallel runs must be non-blocking for the overall batch.
* If a worker encounters an error, timeout, or unparseable input:
  - Do **NOT** throw an unhandled exception that crashes the batch.
  - Return a valid fallback JSON payload with `status: "failed"` and an empty `data` array.

---

## 2. Output Contract Schema

All worker nodes operating under this skill must return a payload conforming to [output-contract-schema.json](file:///Users/coreymcmillan/code/stella/skills/parallel-fanout-worker/references/output-contract-schema.json):

```json
{
  "node_id": "worker_file_jwt_py",
  "status": "success",
  "execution_time_ms": 1420,
  "data": [
    {
      "item_id": "rule_sec_01",
      "severity": "high",
      "location": "src/auth/jwt.py:L45",
      "summary": "Hardcoded JWT secret fallback detected."
    }
  ],
  "error": null
}
```

---

## 3. Deterministic Code Reduction

Once parallel workers complete their tasks, the orchestrator flattens and deduplicates worker results using pure deterministic code rather than calling another LLM node.

### Deterministic Reduction Protocol (Python Example)
```python
def reduce_worker_outputs(results: list[dict]) -> list[dict]:
    """Flattens worker responses, removes failed payloads, and dedupes items by location."""
    combined = []
    seen_keys = set()
    
    for res in results:
        if res.get("status") != "success":
            continue
        for item in res.get("data", []):
            dedupe_key = f"{item.get('location')}::{item.get('item_id')}"
            if dedupe_key not in seen_keys:
                seen_keys.add(dedupe_key)
                combined.append(item)
                
    return combined
```

---

## 4. Checklist for Parallel Worker Implementation

- [ ] Is worker scope strictly isolated to 1 file / 1 item?
- [ ] Is output returned as validated, parsable JSON?
- [ ] Are failures trapped and converted to empty result sets?
- [ ] Is workspace write isolation active if file edits are being performed?
