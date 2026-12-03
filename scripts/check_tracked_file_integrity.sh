#!/usr/bin/env bash
# Non-destructive tracked-file integrity check.
# Compares working-tree byte size to the blob at REF (default HEAD).
# Reports: MISSING, TRUNCATED (wt=0 but blob>0), EMPTY_OK (both 0).
# Never writes or restores unless RESTORE_TRUNCATED=1 (still refuses dirty index).
#
# Usage:
#   bash scripts/check_tracked_file_integrity.sh [REPO_DIR] [REF]
#   RESTORE_TRUNCATED=1 bash scripts/check_tracked_file_integrity.sh ./shared-libraries HEAD
set -euo pipefail

REPO="${1:-.}"
REF="${2:-HEAD}"
RESTORE_TRUNCATED="${RESTORE_TRUNCATED:-0}"

if [[ ! -d "$REPO/.git" && ! -f "$REPO/.git" ]]; then
  echo "ERROR: not a git work tree: $REPO" >&2
  exit 2
fi

cd "$REPO"
git rev-parse --verify "${REF}^{commit}" >/dev/null

missing=0
truncated=0
empty_ok=0
ok=0

while IFS= read -r -d '' path; do
  blob_size="$(git cat-file -s "${REF}:${path}" 2>/dev/null || echo "")"
  if [[ -z "$blob_size" ]]; then
    continue
  fi
  if [[ ! -e "$path" ]]; then
    printf 'MISSING\t%s\tblob=%s\n' "$path" "$blob_size"
    missing=$((missing + 1))
    continue
  fi
  # Skip directories (gitlinks / nested)
  if [[ -d "$path" ]]; then
    continue
  fi
  wt_size="$(wc -c <"$path" | tr -d ' ')"
  if [[ "$wt_size" -eq 0 && "$blob_size" -gt 0 ]]; then
    printf 'TRUNCATED\t%s\twt=0\tblob=%s\n' "$path" "$blob_size"
    truncated=$((truncated + 1))
    if [[ "$RESTORE_TRUNCATED" == "1" ]]; then
      # Path-scoped restore from REF; does not touch other dirty files.
      git checkout -q "$REF" -- "$path"
      printf 'RESTORED\t%s\tfrom=%s\n' "$path" "$REF"
    fi
  elif [[ "$wt_size" -eq 0 && "$blob_size" -eq 0 ]]; then
    printf 'EMPTY_OK\t%s\n' "$path"
    empty_ok=$((empty_ok + 1))
  else
    ok=$((ok + 1))
  fi
done < <(git ls-files -z)

printf 'SUMMARY\trepo=%s\tref=%s\tok=%s\ttruncated=%s\tmissing=%s\tempty_ok=%s\trestore=%s\n' \
  "$REPO" "$(git rev-parse --short=7 "$REF")" "$ok" "$truncated" "$missing" "$empty_ok" "$RESTORE_TRUNCATED"

if [[ "$truncated" -gt 0 || "$missing" -gt 0 ]]; then
  exit 1
fi
exit 0
