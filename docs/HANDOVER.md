# CoOps-Platform Handover

> 2026-12-03 · Host: MEDIIOT-SKLEE · Branch: `main`

## Git

| Item | Value |
|------|-------|
| Baseline (prior tip) | `10450cd77a0b5ee12bb7daac06d6aaf7f0c6ffc9` |
| Reliability tip (= origin/main) | `2117ca66bc0d78956c5adbb205873be658397fc9` |
| Feature (ontology) | `71e4bb96e22cf78e96a18e91c35292d1fc05a13d` |
| Remote | `https://github.com/sangkny/CoOps-Platform.git` |
| Dirty at start of reliability pass | clean (0) |

## This reliability checkpoint

- Integrity scripts + findings doc; ontology hardening; integration evidence
- Astryx: **NOT_APPLICABLE**
- CI: **CI_DEFERRED** (workflow_dispatch / path-filtered PR only)

## Verification (local)

- `coops-api-dev` healthy; restart → healthy ~9s; `:8003` health+ontology 200
- shared-libs mount tip `073dd8f` (successor of `b1b945c`); import smoke OK
- Integrity vs HEAD: truncated=0 (host/WSL)
- Full suite: `pytest -m "not slow"` in container (see release record)

## Parent platform

See `docs/INTEGRATION-STATUS-2026-12-03.md`. Gateway ops path currently 200;
historical 502 tied to medi-iot restart — no peer edits.

## Next task

Dashboard CoOps page E2E against published ontology contract; optional compose
build-metadata env injection (requires parent authorization).
