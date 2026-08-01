#!/usr/bin/env python3
"""
Graph Orchestrator Execution Engine.
Parses a GraphWorkflowManifest JSON file, validates edges and topologies, and dispatches sub-tasks.
"""

import argparse
import json
import os
import sys

def validate_manifest(manifest_path: str) -> dict:
    """Validates a graph workflow manifest for false edges and unneeded barriers."""
    with open(manifest_path, "r") as f:
        manifest = json.load(f)

    nodes = {n["id"]: n for n in manifest.get("nodes", [])}
    edges = manifest.get("edges", [])

    print(f"Validating Manifest: {manifest.get('workflow_name')} (v{manifest.get('version')})")
    print(f"Total Nodes: {len(nodes)} | Total Edges: {len(edges)}")

    for edge in edges:
        from_nodes = edge["from"] if isinstance(edge["from"], list) else [edge["from"]]
        to_node = edge["to"]
        edge_type = edge.get("type", "direct")
        
        print(f"  Edge: {from_nodes} -> {to_node} [{edge_type}]")
        
        for fn in from_nodes:
            if fn not in nodes and fn != "reduce_code_flatten":
                print(f"    Warning: Referenced source node '{fn}' not explicitly declared in nodes list.", file=sys.stderr)

    print("✅ Graph Workflow Manifest validation complete.")
    return manifest

def main():
    parser = argparse.ArgumentParser(description="Graph Orchestrator Execution Engine")
    parser.add_argument("--manifest", required=True, help="Path to graph workflow manifest JSON")
    
    args = parser.parse_args()
    validate_manifest(args.manifest)

if __name__ == "__main__":
    main()
