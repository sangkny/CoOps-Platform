# Integration status — CoOps vs parent platform (2026-12-03)

> CoOps remains independently verified. Parent failures must not block CoOps work.

## CoOps service (independent)

| Check | Result | Evidence time (UTC) |
|-------|--------|---------------------|
| `GET :8003/health` | 200, `db_connected=true` | 2026-12-03T14:08Z / post-restart 14:09Z |
| `GET :8003/api/v1/ontology/stats` | 200 | same |
| Container `coops-api-dev` | healthy | continuous ~5h then restart recovery ~9s to healthy |
| Restart recovery | healthy within ~9s; health+ontology 200 | 2026-12-03T14:09Z |
| shared-libraries runtime mount tip | `073dd8f` (successor of `b1b945c`) | host git + container import smoke |
| Import smoke | `make_inbox_models`, `make_notification_models`, `install_observability`, `OntologyValidator` | container |

## Shared-libraries compatibility

| Ref | Role | Required symbols for CoOps |
|-----|------|----------------------------|
| `b1b945c` | requested baseline | `make_inbox_models`, `make_notification_models`, `observability/fastapi_install.py` present (read-only `git show` / `cat-file`) |
| `073dd8f` | verified successor currently mounted | same exports; live import OK in `coops-api-dev` |

Isolated checkout of `b1b945c` into the shared mount was **not** performed (would
mutate peer worktree / violate no-peer-edit constraint). Compatibility is
classified as: **API-compatible with `b1b945c`; runtime-verified on successor `073dd8f`.**

## Parent gateway / MEDI (observe-only)

### Historical incident (prior session, 2026-12-03 ~09:18Z)

- After `coops-api` recreate, `GET :8090/api/ops/api/v1/ontology/stats` returned **502**.
- `medi-iot-api-dev` was in a **Restarting** loop; `nginx -s reload` failed with
  `host not found in upstream "medi-iot-api:8000"`.
- Direct CoOps `:8003` remained healthy — gateway 502 was **not** a CoOps outage.

### Current observation (2026-12-03 ~14:08Z)

| Check | Result |
|-------|--------|
| `GET :8090/api/ops/api/v1/ontology/stats` | **200** |
| `GET :8090/api/ops/health` | **200** |
| `GET :8090/api/medical/health` | **200** |
| `medi-iot-api-dev` | running, healthy, `RestartCount=0` |
| `api-gateway-dev` | running, `RestartCount=0` |

Parent owner note: gateway 502 correlated with medi-iot DNS/upstream unavailability
during restart storms; recover by restoring medi-iot health then restarting/reloading
gateway. **No peer repos modified** for this evidence collection.

## Astryx / Design System

**NOT_APPLICABLE** (API-only). See `docs/ASTRYX-APPLICABILITY.md`.
