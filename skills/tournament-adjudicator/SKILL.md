---
name: tournament-adjudicator
description: Comparative evaluation skill for tournament selection and generate-and-filter topologies. Enables agents to perform pairwise candidate comparisons, eliminate absolute score inflation, and select optimal solutions objectively.
---

# 🏆 Tournament Adjudicator Skill

The **Tournament Adjudicator** skill equips an agent to perform objective candidate selection through **pairwise comparative elimination** and **generate-and-filter rubrics**.

---

## 1. Why Pairwise Tournaments Beat Absolute Scoring

When an agent is asked to evaluate 5 candidates independently on a scale of 1-10, it frequently assigns identical high scores (e.g. 9/10) to all candidates due to positive bias.

**Pairwise Tournaments** force direct head-to-head comparison between two choices at a time:
> *"Comparing Candidate A against Candidate B on Criteria X, which single candidate performs better and why?"*

This yields a deterministic ranking with clear comparative rationales.

---

## 2. Tournament Bracket Protocol (`tournament_runner.py`)

Agents or python orchestrators can run knockout brackets using [`references/tournament_runner.py`](file:///Users/coreymcmillan/code/stella/skills/tournament-adjudicator/references/tournament_runner.py):

```
Round 1 (Pairwise)            Semis                         Final
[Candidate A] ──┐
                ├──► [Winner 1] ──┐
[Candidate B] ──┘                 │
                                  ├──► [Final Winner]
[Candidate C] ──┐                 │
                ├──► [Winner 2] ──┘
[Candidate D] ──┘
```

### Execution Steps
1. **Candidate Ingestion**: Accept $N$ candidate inputs (code implementations, naming options, design specs).
2. **Deterministic Matchmaking**: Pair candidates into round-robin or knockout brackets.
3. **Adjudication Node**: Run a lightweight LLM node on each pair evaluating against strict criteria.
4. **Advancement**: Advance winners to the next bracket until a single optimal candidate remains.

---

## 3. Generate-and-Filter Topology

For open-ended generation (e.g., generating code solutions or naming candidates):
1. **Fan-Out Generation**: Produce $M$ raw candidates in parallel.
2. **Hard-Constraint Filter**: Use pure deterministic code/regex to drop candidates violating hard constraints (e.g., length, forbidden tokens, syntax errors).
3. **Tournament Selection**: Run remaining candidates through the Tournament Adjudicator.

---

## 4. Output Schema

Adjudicator nodes **MUST** return structured evaluation results:

```json
{
  "match_id": "r1_m1",
  "candidate_a": "solution_v1",
  "candidate_b": "solution_v2",
  "winner": "solution_v2",
  "margin": "decisive",
  "rationale": "solution_v2 handles memory cleanup gracefully, whereas solution_v1 leaks handles on early return."
}
```
