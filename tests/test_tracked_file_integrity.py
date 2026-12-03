"""Tracked-file integrity helper — detects unexpected truncation (wt=0, blob>0).

Runs on hosts with ``git`` available. Skipped inside slim Docker images without git
(CI_DEFERRED / coops-api-dev). Pre-publish gate: run on the developer host or WSL.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "check_tracked_file_integrity.py"

pytestmark = pytest.mark.skipif(
    shutil.which("git") is None,
    reason="git binary required for tracked-file integrity checks",
)


def test_integrity_script_clean_against_head() -> None:
    """Working tree must not show TRUNCATED/MISSING vs HEAD."""
    proc = subprocess.run(
        ["python", str(SCRIPT), str(REPO), "HEAD"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert "SUMMARY" in proc.stdout, proc.stdout + proc.stderr
    assert "truncated=0" in proc.stdout, proc.stdout
    assert "missing=0" in proc.stdout, proc.stdout
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_integrity_script_flags_synthetic_truncation(tmp_path: Path) -> None:
    """Intentional empty blob is EMPTY_OK; wipe of non-empty tracked file is TRUNCATED."""
    subprocess.run(["git", "init"], cwd=tmp_path, check=True, capture_output=True)
    subprocess.run(
        ["git", "config", "user.email", "integrity@test.local"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "integrity"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
    )
    (tmp_path / "keep.py").write_text("print('ok')\n", encoding="utf-8")
    (tmp_path / "empty_ok.txt").write_text("", encoding="utf-8")
    subprocess.run(["git", "add", "keep.py", "empty_ok.txt"], cwd=tmp_path, check=True)
    subprocess.run(
        ["git", "commit", "-m", "seed"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
    )
    (tmp_path / "keep.py").write_text("", encoding="utf-8")

    proc = subprocess.run(
        ["python", str(SCRIPT), str(tmp_path), "HEAD"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert "TRUNCATED\tkeep.py" in proc.stdout, proc.stdout
    assert "EMPTY_OK\tempty_ok.txt" in proc.stdout, proc.stdout
    assert proc.returncode == 1
