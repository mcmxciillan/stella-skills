# 🕸️ Graph Engineering Agent Skill Suite

A production-ready, downloadable suite of **Agent Skills** designed to equip AI agents (Claude Code, Antigravity, AutoGen, LangGraph, custom SDKs) with the principles of **Graph Engineering**.

Rather than relying on brittle, slow sequential chains ("step 1 $\rightarrow$ step 2 $\rightarrow$ step 3"), this suite teaches agents to architect multi-agent systems as **directed graphs**—maximizing parallelism, eliminating context window breakdown, lowering costs through model tiering, and ensuring high-confidence results through adversarial verification.

---

## 📁 Package Sitemap & Included Skills

| Skill Directory | Description | Included Executables / References | Primary Use Case |
| :--- | :--- | :--- | :--- |
| [`skills/graph-orchestrator`](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/SKILL.md) | **Master Architect Skill**: Topologies, node vs edge separation, streaming vs barriers, model tiering, cost optimization. | [`graph_runner.py`](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/scripts/graph_runner.py), [`manifest_template.json`](file:///Users/coreymcmillan/code/stella/skills/graph-orchestrator/examples/manifest_template.json) | Task decomposition & graph layout |
| [`skills/adversarial-verifier`](file:///Users/coreymcmillan/code/stella/skills/adversarial-verifier/SKILL.md) | **Quality Control Skill**: Edge-level zero-trust auditing, disproof attempts, eliminating self-preferential bias. | [`disproof_auditor.py`](file:///Users/coreymcmillan/code/stella/skills/adversarial-verifier/scripts/disproof_auditor.py), [`audit-rubric.md`](file:///Users/coreymcmillan/code/stella/skills/adversarial-verifier/references/audit-rubric.md) | Verifying findings, reviewing diffs |
| [`skills/parallel-fanout-worker`](file:///Users/coreymcmillan/code/stella/skills/parallel-fanout-worker/SKILL.md) | **Parallel Execution Skill**: Workspace isolation (worktrees), JSON schemas, deterministic zero-cost reduction. | [`isolate_worktree.py`](file:///Users/coreymcmillan/code/stella/skills/parallel-fanout-worker/scripts/isolate_worktree.py), [`output-contract-schema.json`](file:///Users/coreymcmillan/code/stella/skills/parallel-fanout-worker/references/output-contract-schema.json) | Parallel file scans, batch jobs |
| [`skills/converging-loop-hunter`](file:///Users/coreymcmillan/code/stella/skills/converging-loop-hunter/SKILL.md) | **Iterative Discovery Skill**: Loop-until-dry stopping criteria, dual history ledger tracking (confirmed + rejected). | [`ledger_loop.py`](file:///Users/coreymcmillan/code/stella/skills/converging-loop-hunter/references/ledger_loop.py) | Bug sweeps, recursive audits |
| [`skills/tournament-adjudicator`](file:///Users/coreymcmillan/code/stella/skills/tournament-adjudicator/SKILL.md) | **Comparative Selection Skill**: Pairwise elimination brackets, generate-and-filter rubrics. | [`tournament_runner.py`](file:///Users/coreymcmillan/code/stella/skills/tournament-adjudicator/references/tournament_runner.py) | Naming, ranking, choosing options |

---

## 🛠️ Built-in Helper Executables

This skill suite includes executable CLI scripts that AI agents can run directly via terminal:

```bash
# 1. Validate a declarative Graph Workflow Manifest
python3 skills/graph-orchestrator/scripts/graph_runner.py --manifest skills/graph-orchestrator/examples/manifest_template.json

# 2. Create isolated Git worktrees for parallel file-writing workers
python3 skills/parallel-fanout-worker/scripts/isolate_worktree.py create --repo . --node-id worker_01

# 3. Run automated disproof auditing on candidate code patches
python3 skills/adversarial-verifier/scripts/disproof_auditor.py --file src/auth/jwt.py --test-cmd "pytest"
```

---

## 🚀 Installation & Usage

### Method 1: Google Antigravity / Claude Code Skills Directory
Copy the `skills/` directory directly into your project or global agent configuration directory:

```bash
# Copy to local project skills directory
cp -r skills/ /path/to/your/project/skills/

# Or copy to global Antigravity / Claude skills directory
cp -r skills/* ~/.gemini/antigravity-cli/skills/
```

### Method 2: Direct Activation in Agent Prompts
Refer your agent to the specific `SKILL.md` file when delegating orchestration tasks:

```
"Act as a graph architect using the instructions in skills/graph-orchestrator/SKILL.md. 
Decompose the security audit task into a parallel diamond topology with adversarial verification."
```

---

## 📜 Principles & Core Takeaways

1. **Order is NOT an edge**: If Node B does not consume Node A's data, run them in parallel.
2. **Deterministic Reduction is Free**: Use plain code (Python/JS) to flatten and deduplicate worker array outputs—never waste LLM tokens on plumbing.
3. **Verify Adversarially**: Never let an agent evaluate its own work. Route candidate outputs to an independent verifier node instructed to attempt disproof.
4. **Maintain Full Ledgers**: In iterative loops, track both *confirmed* and *rejected* candidates to prevent infinite loops.

---

## 📄 License
MIT License. Free to use, adapt, and distribute for all AI agent projects.
