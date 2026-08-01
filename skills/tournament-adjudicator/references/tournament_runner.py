#!/usr/bin/env python3
"""
Pairwise Tournament Bracket Engine for Tournament Adjudicator.
Runs head-to-head candidate comparisons to eliminate positive score inflation.
"""

import json
from typing import Callable

def run_tournament(candidates: list[dict], judge_fn: Callable[[dict, dict], dict]) -> dict:
    """
    Executes a knockout tournament bracket across candidates.
    judge_fn(cand_a, cand_b) -> {"winner": cand_a | cand_b, "rationale": str}
    """
    if not candidates:
        raise ValueError("Candidate list cannot be empty.")
    if len(candidates) == 1:
        return candidates[0]

    current_round = candidates
    round_num = 1

    while len(current_round) > 1:
        next_round = []
        print(f"--- Tournament Round {round_num} ({len(current_round)} candidates) ---")
        
        # Match up candidates pairwise
        for i in range(0, len(current_round), 2):
            if i + 1 < len(current_round):
                cand_a = current_round[i]
                cand_b = current_round[i+1]
                match_result = judge_fn(cand_a, cand_b)
                winner = match_result["winner"]
                print(f"Match: {cand_a.get('id')} vs {cand_b.get('id')} -> Winner: {winner.get('id')}")
                next_round.append(winner)
            else:
                # Bye for odd candidate out
                print(f"Bye: {current_round[i].get('id')} advances automatically.")
                next_round.append(current_round[i])
                
        current_round = next_round
        round_num += 1

    return current_round[0]

if __name__ == "__main__":
    # Mock example
    items = [{"id": f"cand_{i}"} for i in range(1, 5)]
    mock_judge = lambda a, b: {"winner": a if a["id"] < b["id"] else b, "rationale": "Mock comparison"}
    winner = run_tournament(items, mock_judge)
    print(f"Overall Tournament Winner: {winner['id']}")
