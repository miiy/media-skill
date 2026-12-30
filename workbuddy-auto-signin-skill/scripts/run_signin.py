#!/usr/bin/env python3
"""Run the local WorkBuddy auto sign-in script (signin.py).

The heavy lifting lives in the upstream `signin.py` (single file, stdlib only).
This wrapper only locates that script and forwards a mode argument, so the
skill directory stays read-only and never stores credentials or tokens.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

MODES = (
    "auto",
    "silent",
    "growth",
    "silent-poll",
    "silent-growth",
    "doctor",
    "status",
    "claim",
    "all",
)

DEFAULT_ROOTS = (
    Path.cwd(),
    Path.home() / "WorkBuddy",
    Path.home() / "projects",
)


def _candidates(roots: list[Path]) -> list[Path]:
    found: list[Path] = []
    for root in roots:
        if not root.is_dir():
            continue
        if root.name == "workbuddy-auto-signin" and (root / "signin.py").is_file():
            found.append(root / "signin.py")
        direct = root / "workbuddy-auto-signin" / "signin.py"
        if direct.is_file():
            found.append(direct)
        for pattern in ("*/workbuddy-auto-signin/signin.py", "*/*/workbuddy-auto-signin/signin.py"):
            try:
                found.extend(p for p in root.glob(pattern) if p.is_file())
            except OSError:
                continue
    return found


def locate_script(explicit: str | None) -> Path:
    """Resolve signin.py from --script, env var, or common install locations."""
    if explicit:
        path = Path(explicit).expanduser()
        if not path.is_file():
            raise SystemExit(f"signin.py not found at: {path}")
        return path

    env = os.environ.get("WORKBUDDY_SIGNIN_SCRIPT")
    if env:
        path = Path(env).expanduser()
        if not path.is_file():
            raise SystemExit(f"WORKBUDDY_SIGNIN_SCRIPT points to a missing file: {path}")
        return path

    roots = list(DEFAULT_ROOTS)
    extra = os.environ.get("WORKBUDDY_SIGNIN_ROOTS")
    if extra:
        roots = [Path(p).expanduser() for p in extra.split(os.pathsep) if p] + roots

    found = _candidates(roots)
    unique = sorted({p.resolve() for p in found})
    if not unique:
        raise SystemExit(
            "Cannot find workbuddy-auto-signin/signin.py. "
            "Install it into the workspace: git clone https://github.com/88lin/workbuddy-auto-signin.git workbuddy-auto-signin ; "
            "or pass --script /path/to/signin.py / set WORKBUDDY_SIGNIN_SCRIPT."
        )
    if len(unique) > 1:
        # Prefer the most recently updated copy, mirroring "newest install wins".
        unique.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return unique[0]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the local WorkBuddy sign-in script with a chosen mode.",
    )
    parser.add_argument(
        "mode",
        nargs="?",
        default="auto",
        choices=MODES,
        help="signin.py mode (default: auto)",
    )
    parser.add_argument(
        "--account",
        default=None,
        help="Account alias passed through to signin.py (e.g. current or a bound name)",
    )
    parser.add_argument("--script", default=None, help="Explicit path to signin.py")
    parser.add_argument(
        "--print-command",
        action="store_true",
        help="Only print the resolved command, do not run it",
    )
    args = parser.parse_args()

    script = locate_script(args.script)
    python = shutil.which("python3") or sys.executable
    cmd = [python, str(script), args.mode]
    if args.account:
        cmd += ["--account", args.account]

    if args.print_command:
        print(" ".join(cmd))
        return 0

    try:
        completed = subprocess.run(cmd, timeout=420)
    except subprocess.TimeoutExpired:
        print(
            '{"result":"TIMEOUT","report":"signin.py 运行超时（420 秒），请检查网络后重试。","needs_attention":true}',
            file=sys.stdout,
        )
        return 124
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
