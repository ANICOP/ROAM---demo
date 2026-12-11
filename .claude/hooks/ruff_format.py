"""PostToolUse hook: run `ruff format` on a Python file Claude just edited.

Always exits 0 so it never blocks Claude, e.g. when ruff or the venv is missing.
"""

import json
import subprocess
import sys

try:
    payload = json.load(sys.stdin)
    path = (payload.get("tool_input") or {}).get("file_path", "")
    if path.endswith(".py"):
        subprocess.run(
            [sys.executable, "-m", "ruff", "format", "--quiet", path],
            check=False,
            capture_output=True,
            timeout=30,
        )
except Exception:
    pass

sys.exit(0)
