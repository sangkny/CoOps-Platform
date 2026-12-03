# CoOps-Platform Handover

> 2026-12-03 · Host: MEDIIOT-SKLEE · Branch: `main`

## Git

| Item | Value |
|------|-------|
| Initial local/remote SHA | `1b18cce56656c617ad89ea4eae5053d4a125fd30` |
| Final local/remote tip | `5603b09f98f3218f6cec38b6b395ce500254a582` (= `origin/main`) |
| Feature commit | `71e4bb96e22cf78e96a18e91c35292d1fc05a13d` |
| Remote | `https://github.com/sangkny/CoOps-Platform.git` |
| Dirty (pre-checkpoint) | 12 tracked files emptied to 0 bytes (restored from HEAD); empty untracked ontology/.github stubs |

## What landed this checkpoint

- Implemented `api/ontology.py` + schema/service for dashboard `/ontology/stats`
- Health/root expose build metadata
- Architecture / Roadmap / Astryx / Release notes under `docs/`
- Local verification via `coops-api-dev` pytest (preferred over cloud CI)

## Astryx

**NOT_APPLICABLE** — no first-party web UI in this repo. See `docs/ASTRYX-APPLICABILITY.md`.

## Ops notes

- Compose service: `coops-api` → host `8003`
- Shared libs mounted from parent `projects/shared-libraries` (not vendored commit)
- Full suite CI: **CI_DEFERRED**; use `workflow_dispatch` smoke only

## Next task

Verify ontology stats against dashboard CoOps page, then continue Stripe/notifications product backlog per `docs/ROADMAP.md`.
