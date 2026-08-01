#!/usr/bin/env python3
"""
Persistent History Ledger & Loop-Until-Dry Engine for Converging Loop Hunter.
Tracks confirmed and rejected candidate hashes to eliminate infinite rediscovery loops.
"""

import hashlib
import json
import os
import sys

class LedgerEngine:
    def __init__(self, ledger_file: str = ".agent_loop_ledger.json"):
        self.ledger_file = ledger_file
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
            except Exception as e:
                print(f"Error loading ledger: {e}", file=sys.stderr)

    def save(self):
        parent_dir = os.path.dirname(os.path.abspath(self.ledger_file))
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
            
        with open(self.ledger_file, "w") as f:
            json.dump({
                "confirmed": list(self.confirmed),
                "rejected": list(self.rejected)
            }, f, indent=2)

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

if __name__ == "__main__":
    ledger = LedgerEngine()
    print(f"Ledger initialized. Confirmed items: {len(ledger.confirmed)}, Rejected items: {len(ledger.rejected)}")
