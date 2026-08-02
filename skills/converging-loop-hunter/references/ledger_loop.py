#!/usr/bin/env python3
"""
Persistent History Ledger & Loop-Until-Dry Engine for Converging Loop Hunter.
Tracks confirmed and rejected candidate hashes and enforces the 3-way stopping condition:
1. Dry Threshold (K consecutive empty rounds)
2. Max Iterations Cap
3. Cumulative Token/Cost Budget Limit
"""

import hashlib
import json
import os
import sys

class LedgerEngine:
    def __init__(self, ledger_file: str = ".agent_loop_ledger.json", max_token_budget: int = 100000):
        self.ledger_file = ledger_file
        self.max_token_budget = max_token_budget
        self.consumed_tokens = 0
        self.confirmed = set()
        self.rejected = set()
        self._load()

    def _load(self):
        if os.path.exists(self.ledger_file):
            try:
                with open(self.ledger_file, "r") as f:
                    data = json.load(f)
                    self.confirmed = set(data.get("confirmed", []))
                    self.rejected = set(data.get("rejected", []))
                    self.consumed_tokens = data.get("consumed_tokens", 0)
            except Exception as e:
                print(f"Error loading ledger: {e}", file=sys.stderr)

    def save(self):
        parent_dir = os.path.dirname(os.path.abspath(self.ledger_file))
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
            
        with open(self.ledger_file, "w") as f:
            json.dump({
                "confirmed": list(self.confirmed),
                "rejected": list(self.rejected),
                "consumed_tokens": self.consumed_tokens
            }, f, indent=2)

    def add_token_cost(self, tokens: int):
        self.consumed_tokens += tokens
        self.save()

    def is_budget_exceeded(self) -> bool:
        return self.consumed_tokens >= self.max_token_budget

    def hash_candidate(self, candidate_payload: dict | str) -> str:
        """Generates a stable SHA-256 fingerprint for a candidate finding."""
        if isinstance(candidate_payload, dict):
            serialized = json.dumps(candidate_payload, sort_keys=True)
        else:
            serialized = str(candidate_payload)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def is_seen(self, candidate_payload: dict | str) -> bool:
        """Checks if a candidate has been evaluated previously (confirmed or rejected)."""
        h = self.hash_candidate(candidate_payload)
        return h in self.confirmed or h in self.rejected

    def record_confirmed(self, candidate_payload: dict | str):
        h = self.hash_candidate(candidate_payload)
        self.confirmed.add(h)
        self.save()

    def record_rejected(self, candidate_payload: dict | str):
        h = self.hash_candidate(candidate_payload)
        self.rejected.add(h)
        self.save()

def should_terminate_loop(iteration: int, max_iterations: int, consecutive_dry: int, dry_threshold: int, ledger: LedgerEngine) -> tuple[bool, str]:
    """Evaluates the mandatory 3-way stopping conditions."""
    if consecutive_dry >= dry_threshold:
        return True, f"Dry Threshold Reached ({consecutive_dry} consecutive empty rounds)."
    if iteration >= max_iterations:
        return True, f"Max Iterations Cap Reached ({iteration}/{max_iterations})."
    if ledger.is_budget_exceeded():
        return True, f"Token Budget Exceeded ({ledger.consumed_tokens}/{ledger.max_token_budget})."
    return False, ""

if __name__ == "__main__":
    ledger = LedgerEngine()
    print(f"Ledger initialized. Confirmed: {len(ledger.confirmed)}, Rejected: {len(ledger.rejected)}, Tokens: {ledger.consumed_tokens}/{ledger.max_token_budget}")
