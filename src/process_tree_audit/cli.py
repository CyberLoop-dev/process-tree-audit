import argparse
import json
import sys
from .core import build_tree, snapshot_processes


def main():
    parser = argparse.ArgumentParser(description="Inspect process parent-child relationships without changing process state.")
    parser.add_argument("--pid", type=int, help="show only this process and its descendants")
    parser.add_argument("--json", action="store_true", help="print JSON output")
    args = parser.parse_args()
    try:
        tree = build_tree(snapshot_processes(), args.pid)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(tree, indent=2))
    else:
        def show(node, depth=0):
            rss = node["rss_bytes"]
            memory = f"{rss / (1024 * 1024):.1f} MiB" if rss is not None else "memory n/a"
            print("  " * depth + f"{node['name']}  pid={node['pid']} ppid={node['ppid']}  {memory}  user={node['username']}")
            for child in node.get("children", []):
                show(child, depth + 1)
        for root in tree:
            show(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
