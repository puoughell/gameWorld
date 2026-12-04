#!/usr/bin/env python3
"""Print the example image for one settei stage, or list every example."""

from __future__ import annotations

import argparse
import sys

from common import EXAMPLES, example_path


def main() -> int:
    parser = argparse.ArgumentParser(description="打印设定图阶段的示例图路径")
    parser.add_argument(
        "name",
        nargs="?",
        help="阶段名或 uniform。省略则列出全部",
    )
    args = parser.parse_args()
    names = (args.name,) if args.name else tuple(EXAMPLES)
    missing = False
    for name in names:
        path = example_path(name)
        if path.is_file():
            print(f"{name}\t{path}")
        else:
            print(f"{name}\tMISSING\t{path}", file=sys.stderr)
            missing = True
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
