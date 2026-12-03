# File integrity findings — 2026-12-03

## Observation (prior checkpoint)

On 2026-12-03 prior to publication, `git status` showed **12 tracked paths** as
modified with `git diff` reporting full-file deletions to the empty blob
(`e69de29`). Working-tree sizes were **0 bytes**. Paths included `main.py`,
`requirements.txt`, and multiple `api/*` / `services/*` / `tests/*` modules that
had non-zero blobs at `HEAD` (`1b18cce`).

Separately, **untracked** empty placeholders existed
(`api/ontology.py`, `.github/workflows/*.yml`, …) — content never committed until
the ontology stats feature commit.

## Evidence gathered (this checkpoint)

| Evidence | Result |
|----------|--------|
| Current `git ls-files` zero-byte scan | **0** truncated tracked files |
| `scripts/check_tracked_file_integrity.sh` vs `HEAD` | `ok=76 truncated=0 missing=0 empty_ok=0` |
| Git history of accidental empty commits of those 12 paths | **None** — truncations were **worktree-only**, never pushed |
| Restored content | `git checkout -- <paths>` from `HEAD` (prior session); not committed as empties |
| Timestamps | Restored API modules rewritten **2026-12-03 ~18:11 KST**; some unrelated files still show **2026-08-09** mtime; `.git/COMMIT_MSG_TMP.txt` is 0-byte dated Aug 9 (git metadata noise, not a tracked source file) |
| Agent transcripts for this workspace | No durable transcript corpus under the CoOps project path to attribute an automating agent |

## Root-cause classification

**Not proven.** Compatible with accidental editor/tool truncation or a bulk
write-empty event on the Windows↔WSL bind mount. **Excluded** with evidence:
intentional commit of empty sources to `origin/main` (remote never contained
those empties).

## Recurrence detection

- Tracked copy: `scripts/check_tracked_file_integrity.sh` (parent script reused)
- Python twin: `scripts/check_tracked_file_integrity.py` (host/WSL; Docker image lacks `git`)
- Tests: `tests/test_tracked_file_integrity.py` (skip if `git` missing)
- Pre-publish: run integrity check **before** `git add` / push

Intentionally empty tracked files (blob size 0) are reported as `EMPTY_OK` and
do not fail the gate.
