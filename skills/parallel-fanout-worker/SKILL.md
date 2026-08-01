---
name: parallel-fanout-worker
description: Execution skill for parallel worker nodes in graph topologies. Enforces workspace isolation (worktrees), fault-tolerant batch processing, strict JSON output contracts, and zero-LLM-cost deterministic reduction.
---

# ⚡ Parallel Fan-Out Worker Skill

The **Parallel Fan-Out Worker** skill governs subagent nodes running in parallel across a fan-out topology. It ensures that parallel executions remain isolated, handle failures gracefully, adhere to strict data contracts, and integrate seamlessly with deterministic reduction pipelines.

---

## 1. Core Directives for Parallel Workers

### A. Workspace Isolation (Git Worktrees)
When parallel worker nodes write or edit files in a repository:
* **Requirement**: Each worker MUST run in an isolated environment using Git worktrees.
* **Helper Script**: Agents can invoke the built-in worktree manager:
  ```bash
  # Create temporary isolated worktree for node_102
  WORKTREE_PATH=$(python3 skills/parallel-fanout-worker/scripts/isolate_worktree.py create --repo . --node-id node_102)
  
  # Run worker inside WORKTREE_PATH
  
  # Cleanup worktree when finished
  python3 skills/parallel-fanout-worker/scripts/isolate_worktree.py remove --worktree "$WORKTREE_PATH"
  ```

### B. Fault Tolerance & Fallback Strategy
* Parallel runs must be non-blocking for the overall batch.
* If a worker encounters an error, timeout, or unparseable input:
  - Do **NOT** throw an unhandled exception that crashes the batch.
  - Return a valid fallback JSON payload with `status: "failed"` and an empty `data` array.

---

## 2. Worker System Prompt Template

When initializing a subagent worker node, inject this prompt header:

```markdown
You are executing as a Bounded Worker Node in a parallel Fan-Out Graph.
- Target Scope: {{TARGET_FILE_OR_ITEM}}
- Input Parameters: {{INPUT_PARAMS_JSON}}

DIRECTIVES:
1. Focus exclusively on your target scope. Do not scan or modify outside files.
2. Produce your final output ONLY as a valid JSON object matching the ParallelWorkerOutputContract schema.
3. If an error occurs, set status="failed", set error="<description>", and return an empty data list.
```

---

## 3. Output Contract Schema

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

## 4. Deterministic Code Reduction (Zero LLM Cost)

Once parallel workers complete their tasks, the orchestrator flattens and deduplicates worker results using pure deterministic code:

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

## 5. Checklist for Parallel Worker Implementation

- [ ] Is worker scope strictly isolated to 1 file / 1 item?
- [ ] Is output returned as validated, parsable JSON?
- [ ] Are failures trapped and converted to empty result sets?
- [ ] Is workspace write isolation active if file edits are being performed (`isolate_worktree.py`)?
