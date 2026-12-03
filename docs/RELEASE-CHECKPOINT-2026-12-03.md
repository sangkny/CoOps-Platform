# Release record — Checkpoint 2026-12-03

| Field | Value |
|-------|-------|
| Project | CoOps-Platform |
| Channel | GitHub `main` publication (not production deploy) |
| Base SHA | `1b18cce56656c617ad89ea4eae5053d4a125fd30` |
| Checkpoint SHA | `71e4bb96e22cf78e96a18e91c35292d1fc05a13d` |
| Patent / Book artifacts | None published in this checkpoint |
| Confidential data | None |

## Included

- BUSINESS ontology dashboard stats API
- Build metadata on `/` and `/health`
- Docs: architecture, roadmap, handover, Astryx applicability
- Deferred CI workflow (manual dispatch)

## Excluded / unpublished

- Accidental 0-byte truncations of tracked API modules (restored, not committed)
- Empty placeholder `.github/scripts/check_business_pr.py` (removed)
- Parent `projects` submodule gitlink bump (requires separate approval)
- Production deploy / Stripe live keys

## Verification

Local: `docker compose … exec coops-api pytest` (see handover). Cloud full suite: CI_DEFERRED.
