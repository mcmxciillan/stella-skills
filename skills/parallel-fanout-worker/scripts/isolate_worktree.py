#!/usr/bin/env python3
"""
Worktree Isolation Helper for Parallel Fan-Out Worker Nodes.
Creates isolated git worktrees for parallel subagent executions to prevent file write collisions.
"""

import argparse
import os
import subprocess
import sys
import uuid

def create_worktree(base_path: str, node_id: str) -> str:
    """Creates a temporary git worktree for a specific worker node."""
    worktree_dir = os.path.join(base_path, ".worktrees", f"worker_{node_id}_{uuid.uuid4().hex[:6]}")
    branch_name = f"worktree-{node_id}-{uuid.uuid4().hex[:6]}"
    
    os.makedirs(os.path.dirname(worktree_dir), exist_ok=True)
    
    cmd = ["git", "worktree", "add", "-b", branch_name, worktree_dir, "HEAD"]
    res = subprocess.run(cmd, capture_output=True, text=True)
    
    if res.returncode != 0:
        print(f"Error creating worktree: {res.stderr}", file=sys.stderr)
        sys.exit(1)
        
    print(worktree_dir)
    return worktree_dir

def remove_worktree(worktree_dir: str):
    """Removes a git worktree and cleans up its temporary branch."""
    if not os.path.exists(worktree_dir):
        return
        
    cmd = ["git", "worktree", "remove", "--force", worktree_dir]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Warning cleaning worktree: {res.stderr}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="Git Worktree Helper for Fan-Out Worker Nodes")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("--repo", required=True, help="Path to git repository")
    create_parser.add_argument("--node-id", required=True, help="Worker Node ID")
    
    remove_parser = subparsers.add_parser("remove")
    remove_parser.add_argument("--worktree", required=True, help="Path to worktree directory")
    
    args = parser.parse_args()
    
    if args.command == "create":
        create_worktree(args.repo, args.node_id)
    elif args.command == "remove":
        remove_worktree(args.worktree)

if __name__ == "__main__":
    main()
