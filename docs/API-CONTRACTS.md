# CoOps-Platform API contracts (selected)

## Build / health

### `GET /health`

Returns service liveness + DB ping + publication metadata:

- `version`, `git_sha`, `build_updated_at`, `timestamp`, `db_connected`

### `GET /`

Service identity + same build metadata fields + `docs`.

## Ontology stats

### `GET /api/v1/ontology/stats`

Dashboard/ops BUSINESS ontology aggregate.

| Field | Notes |
|-------|-------|
| `domain` | `"business"` |
| `today_validations` | Count of `coops_contract_analyses` since UTC midnight |
| `pass_rate` | `passed/total`; **1.0 when `is_empty`** (no failures observed) |
| `is_empty` | `true` when today's validations == 0 |
| `top_errors` | Top codes from failed analyses (empty when `is_empty`) |
| `high_risk_contracts` | Newest-first, **deduped by `contract_number`**, max 20 |
| `pending_approvals` | `status=pending` and `finalized=false` |
| `generated_at` | ISO-8601 UTC |

### Authorization

- No `Authorization` → **200** (internal dashboard / gateway read; same posture as MEDI ontology stats).
- Valid Bearer access token → **200** (caller logged at debug).
- Present but invalid Bearer → **401**.
- Aggregation DB failure → **503** `{ "error": "ontology_stats_unavailable", ... }`.
