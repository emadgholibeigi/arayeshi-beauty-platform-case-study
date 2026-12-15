"""Run Ruff even when the repository is mounted with the noexec flag."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from ruff import find_ruff_bin


def main() -> int:
    source = Path(find_ruff_bin())
    if os.name != "posix":
        return subprocess.run([str(source), *sys.argv[1:]], check=False).returncode

    with tempfile.NamedTemporaryFile(prefix="arayeshi-ruff-", delete=False) as handle:
        target = Path(handle.name)
    try:
        shutil.copyfile(source, target)
        target.chmod(0o700)
        return subprocess.run([str(target), *sys.argv[1:]], check=False).returncode
    finally:
        target.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
