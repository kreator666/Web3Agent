#!/usr/bin/env python3
"""
校验 defi-kb 中 registry.yaml 与 ABI 文件的一致性。
- 检查 abi_file 是否存在
- 检查 registry 中列出的每个 function name 是否存在于 ABI 的 function 列表中

用法（在 defi-kb 根目录或项目根目录执行）:
  python scripts/validate_registry.py
  或
  python defi-kb/scripts/validate_registry.py
"""

import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("请先安装 PyYAML: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

# 确定 defi-kb 根目录
SCRIPT_DIR = Path(__file__).resolve().parent
DEFI_KB_ROOT = SCRIPT_DIR.parent
REGISTRY_PATH = DEFI_KB_ROOT / "index" / "registry.yaml"


def load_registry():
    with open(REGISTRY_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_abi_function_names(abi_path: Path) -> set:
    """从 ABI JSON 中提取所有 function 的 name。"""
    with open(abi_path, encoding="utf-8") as f:
        abi = json.load(f)
    return {item["name"] for item in abi if item.get("type") == "function"}


def main():
    if not REGISTRY_PATH.exists():
        print(f"错误: 找不到 {REGISTRY_PATH}", file=sys.stderr)
        sys.exit(1)

    data = load_registry()
    protocols = data.get("protocols", [])
    errors = []
    ok_count = 0

    for p in protocols:
        protocol = p.get("protocol", "?")
        abi_file = p.get("abi_file")
        if not abi_file:
            errors.append(f"[{protocol}] 缺少 abi_file")
            continue

        abi_path = DEFI_KB_ROOT / abi_file
        if not abi_path.exists():
            errors.append(f"[{protocol}] abi_file 不存在: {abi_file}")
            continue

        try:
            abi_names = get_abi_function_names(abi_path)
        except Exception as e:
            errors.append(f"[{protocol}] 无法解析 ABI: {e}")
            continue

        for fn in p.get("functions", []):
            name = fn.get("name")
            if not name:
                errors.append(f"[{protocol}] function 缺少 name")
                continue
            if name not in abi_names:
                errors.append(f"[{protocol}] 函数 '{name}' 在 ABI 中不存在")
            else:
                ok_count += 1

    if errors:
        for e in errors:
            print(f"  [FAIL] {e}", file=sys.stderr)
        print(f"\n共 {len(errors)} 个错误, {ok_count} 个函数校验通过。", file=sys.stderr)
        sys.exit(1)

    print(f"校验通过: {ok_count} 个函数与 ABI 一致。")


if __name__ == "__main__":
    main()
