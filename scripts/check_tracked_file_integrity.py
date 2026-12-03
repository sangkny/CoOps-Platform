#!/usr/bin/env python3
"""Non-destructive tracked-file integrity check (Python twin of the bash script).

Compares working-tree byte size to the blob at REF (default HEAD).
Reports: MISSING, TRUNCATED (wt=0 but blob>0), EMPTY_OK (both 0).
Never writes or restores (restore is bash-script only).

Usage:
  python scripts/check_tracked_file_integrity.py [REPO_DIR] [REF]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), *args],
        text=True,
        stderr=subprocess.STDOUT,
    ).strip()


def check(repo: Path, ref: str = "HEAD") -> int:
    _git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}")
    paths = _git(repo, "ls-files", "-z").split("\0")
    missing = truncated = empty_ok = ok = 0
    for path in paths:
        if not path:
            continue
        try:
            blob_size = int(_git(repo, "cat-file", "-s", f"{ref}:{path}"))
        except subprocess.CalledProcessError:
            continue
        wt = repo / path
        if not wt.exists():
            print(f"MISSING\t{path}\tblob={blob_size}")
            missing += 1
            continue
        if wt.is_dir():
            continue
        wt_size = wt.stat().st_size
        if wt_size == 0 and blob_size > 0:
            print(f"TRUNCATED\t{path}\twt=0\tblob={blob_size}")
            truncated += 1
        elif wt_size == 0 and blob_size == 0:
            print(f"EMPTY_OK\t{path}")
            empty_ok += 1
        else:
            ok += 1
    short = _git(repo, "rev-parse", "--short=7", ref)
    print(
        f"SUMMARY\trepo={repo}\tref={short}\tok={ok}\t"
        f"truncated={truncated}\tmissing={missing}\tempty_ok={empty_ok}\trestore=0",
    )
    return 1 if truncated or missing else 0


def main(argv: list[str]) -> int:
    repo = Path(argv[1] if len(argv) > 1 else ".").resolve()
    ref = argv[2] if len(argv) > 2 else "HEAD"
    if not (repo / ".git").exists() and not (repo / ".git").is_file():
        # Allow gitdir file (worktree) via rev-parse
        try:
            _git(repo, "rev-parse", "--git-dir")
        except subprocess.CalledProcessError:
            print(f"ERROR: not a git work tree: {repo}", file=sys.stderr)
            return 2
    try:
        return check(repo, ref)
    except subprocess.CalledProcessError as exc:
        print(exc.output if isinstance(exc.output, str) else exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
