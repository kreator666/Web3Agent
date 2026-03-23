#!/usr/bin/env python3
"""
Generic validator for protocol ABI knowledge base registry.
- Checks abi_file exists
- Checks each listed function name exists in the ABI's function list

Usage:
  python validate_registry.py --root <kb-root>
  python validate_registry.py  # when run from <kb-root>/scripts/, uses parent as root

  Or set KB_ROOT env var:
  KB_ROOT=./defi-kb python validate_registry.py

Requires: pip install pyyaml
"""

import argparse
import json
import os
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Install PyYAML: pip install pyyaml", file=sys.stderr)
    sys.exit(1)


def load_registry(registry_path: Path):
    with open(registry_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_abi_function_names(abi_path: Path) -> set:
    with open(abi_path, encoding="utf-8") as f:
        abi = json.load(f)
    return {item["name"] for item in abi if item.get("type") == "function"}


def main():
    parser = argparse.ArgumentParser(description="Validate registry vs ABI files")
    parser.add_argument(
        "--root",
        "-r",
        default=None,
        help="Knowledge base root directory (default: parent of scripts/ when run from there, else KB_ROOT env)",
    )
    args = parser.parse_args()

    # Resolve KB root
    if args.root:
        kb_root = Path(args.root).resolve()
    elif os.environ.get("KB_ROOT"):
        kb_root = Path(os.environ["KB_ROOT"]).resolve()
    else:
        script_dir = Path(__file__).resolve().parent
        # Assume we're in <kb-root>/scripts/
        kb_root = script_dir.parent

    registry_path = kb_root / "index" / "registry.yaml"
    if not registry_path.exists():
        print(f"Error: registry not found: {registry_path}", file=sys.stderr)
        sys.exit(1)

    data = load_registry(registry_path)
    protocols = data.get("protocols", [])
    errors = []
    ok_count = 0

    for p in protocols:
        protocol = p.get("protocol", "?")
        abi_file = p.get("abi_file")
        if not abi_file:
            errors.append(f"[{protocol}] missing abi_file")
            continue

        abi_path = kb_root / abi_file
        if not abi_path.exists():
            errors.append(f"[{protocol}] abi_file not found: {abi_file}")
            continue

        try:
            abi_names = get_abi_function_names(abi_path)
        except Exception as e:
            errors.append(f"[{protocol}] failed to parse ABI: {e}")
            continue

        for fn in p.get("functions", []):
            name = fn.get("name")
            if not name:
                errors.append(f"[{protocol}] function missing name")
                continue
            if name not in abi_names:
                errors.append(f"[{protocol}] function '{name}' not in ABI")
            else:
                ok_count += 1

    if errors:
        for e in errors:
            print(f"  [FAIL] {e}", file=sys.stderr)
        print(f"\n{len(errors)} error(s), {ok_count} function(s) validated.", file=sys.stderr)
        sys.exit(1)

    print(f"OK: {ok_count} function(s) match ABI.")


if __name__ == "__main__":
    main()
