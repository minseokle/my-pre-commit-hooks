#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path.cwd()
DEFAULT_SCRIPT = Path("tools/run-host-tests.sh")


def main(argv: list[str]) -> int:
    script_rel = Path(argv[0]) if argv else DEFAULT_SCRIPT
    script_path = REPO_ROOT / script_rel

    if not script_path.is_file():
        print(
            f"[host-unit-tests] Expected test runner at {script_rel}.",
            file=sys.stderr,
        )
        print(
            "Add the script to your repository or override the hook args.",
            file=sys.stderr,
        )
        return 1

    bash = shutil.which("bash")
    if bash is None:
        print("[host-unit-tests] bash is not installed.", file=sys.stderr)
        return 1

    completed = subprocess.run([bash, str(script_path)], cwd=REPO_ROOT, check=False)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
