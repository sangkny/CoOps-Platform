# Ontology stats — consumer fixtures (Dashboard)

**Audience:** parent Dashboard owner  
**Provider:** CoOps-Platform (`ops-platform`)  
**Contract:** `docs/API-CONTRACTS.md`  
**XPN-001:** additive fields / auth posture; no breaking removal

## Endpoints

| Path | Auth |
|------|------|
| Direct | `GET http://localhost:8003/api/v1/ontology/stats` |
| Gateway | `GET http://localhost:8090/api/ops/api/v1/ontology/stats` |

## Behavior matrix

| Case | Expect |
|------|--------|
| No `Authorization` | **200** + JSON body |
| Valid access Bearer | **200** |
| Invalid / malformed Bearer | **401** |
| Empty day (`today_validations=0`) | `is_empty=true`, `pass_rate=1.0`, `top_errors=[]` |

## Required JSON fields

`domain`, `service`, `today_validations`, `pass_rate`, `is_empty`, `top_errors`,
`high_risk_contracts`, `pending_approvals`, `generated_at`, `domains_detail`

## Files

| File | Meaning |
|------|---------|
| `example-empty.json` | Canonical empty-day shape |
| `example-populated.json` | Canonical non-empty shape (synthetic) |
| `live-empty-or-current.json` | Captured from running `:8003` (may drift) |
| `headers-401.txt` / `body-401.json` | Invalid bearer response evidence |

## Reproduce

```bash
python scripts/smoke_ontology_contract.py http://127.0.0.1:8003
python scripts/verify_ops_stability.py --rounds 10
```
