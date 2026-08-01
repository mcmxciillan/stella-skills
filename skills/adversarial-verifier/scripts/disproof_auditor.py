#!/usr/bin/env python3
"""
Automated Disproof Auditor for Adversarial Verifier Nodes.
Attempts to disprove candidate code changes or JSON claims via static checks and automated tests.
"""

import argparse
import json
import os
import subprocess
import sys

def verify_code_patch(patch_file: str, test_command: str = None) -> dict:
    """Evaluates a candidate patch by running syntax checks and optional test commands."""
    report = {
        "status": "APPROVED",
        "disproof_attempts": [],
        "confidence_score": 1.0,
        "rejection_reason": None
    }
    
    # Check syntax / compilation
    if patch_file.endswith(".py"):
        res = subprocess.run([sys.executable, "-m", "py_compile", patch_file], capture_output=True, text=True)
        disproof = {
            "claim": "Python code compiles cleanly",
            "disproof_method": f"py_compile {patch_file}",
            "disproven": res.returncode != 0,
            "notes": res.stderr.strip() if res.returncode != 0 else "Compiled cleanly without syntax errors."
        }
        report["disproof_attempts"].append(disproof)
        if res.returncode != 0:
            report["status"] = "REJECTED"
            report["confidence_score"] = 0.0
            report["rejection_reason"] = f"Syntax Compilation Failure: {res.stderr.strip()}"
            return report

    # Optional test command execution
    if test_command and report["status"] == "APPROVED":
        res = subprocess.run(test_command, shell=True, capture_output=True, text=True)
        disproof = {
            "claim": "Unit test suite passes with patch applied",
            "disproof_method": test_command,
            "disproven": res.returncode != 0,
            "notes": res.stdout[-500:] if res.returncode == 0 else res.stderr[-500:]
        }
        report["disproof_attempts"].append(disproof)
        if res.returncode != 0:
            report["status"] = "REJECTED"
            report["confidence_score"] = 0.1
            report["rejection_reason"] = f"Test Failure under command: {test_command}"

    return report

def main():
    parser = argparse.ArgumentParser(description="Adversarial Disproof Auditor")
    parser.add_argument("--file", required=True, help="Path to modified file or patch artifact")
    parser.add_argument("--test-cmd", help="Optional test command to run for empirical disproof")
    
    args = parser.parse_args()
    result = verify_code_patch(args.file, args.test_cmd)
    print(json.dumps(result, indent=2))
    
    if result["status"] == "REJECTED":
        sys.exit(1)

if __name__ == "__main__":
    main()
