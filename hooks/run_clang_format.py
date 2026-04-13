#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import sys


def main(argv: list[str]) -> int:
    clang_format = shutil.which("clang-format")
    if clang_format is None:
        print("[clang-format-core] clang-format is not installed.", file=sys.stderr)
        print("Install clang-format and rerun pre-commit.", file=sys.stderr)
        return 1

    if not argv:
        return 0

    completed = subprocess.run([clang_format, "-i", "-style=file", *argv], check=False)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
