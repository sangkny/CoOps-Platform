# Release record — Reliability Checkpoint 2026-12-03

| Field | Value |
|-------|-------|
| Project | CoOps-Platform |
| Channel | GitHub `main` publication (not production deploy) |
| Base SHA | `10450cd77a0b5ee12bb7daac06d6aaf7f0c6ffc9` |
| Astryx | NOT_APPLICABLE |
| Patent / Book | None |
| Confidential data | None |
| CI | **CI_DEFERRED** |

## Included

- Tracked-file integrity scripts + tests + findings
- Ontology stats hardening (`is_empty`, dedupe, 401 invalid bearer, 503 on aggregate failure)
- API contracts / architecture / roadmap / handover / integration status docs

## Excluded

- Parent compose / gitlink / EyeCare / shared-libraries commits
- Blind restores of unrelated dirty files
- Cloud full pytest workflow execution

## Local verification evidence

- Integrity vs HEAD: `ok=76 truncated=0 missing=0`
- Host integrity tests (`pytest --noconftest`): **2 passed**
- Container `pytest tests/test_ontology_stats.py`: **7 passed**
- Container `pytest -m "not slow"`: **111 passed, 2 skipped** (integrity skipped — no `git` in image)
- Restart recovery: healthy ~9s; health+ontology 200
- Live smoke: ontology 200 (`is_empty=false`, high-risk deduped); invalid Bearer **401**; gateway ops **200**

## Parent-owner packet

- Published tip SHA: `2117ca66bc0d78956c5adbb205873be658397fc9`
- Compatibility: API-compatible with shared-libraries `b1b945c`; runtime-verified on `073dd8f`
- Independent verify: `curl http://localhost:8003/health` and `/api/v1/ontology/stats`
