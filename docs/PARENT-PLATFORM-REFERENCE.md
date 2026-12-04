# Parent / portfolio reference — CoOps-Platform

Canonical portfolio (read-only peer; **no forced sync**):

| Field | Value |
|-------|-------|
| Repository | `sangkny/projects` |
| Revision (adopted) | `PORTFOLIO-ARCH-2026-12-03.2` completed by **`PORTFOLIO-ARCH-2026-12-04.1`** |
| Parent tip observed | `c97f66a1d49a4afcd6b47866d3158c0676a76ae6` |
| Prior pin (`.1`) | `297920876882772beb6f08ce8f3e76b28566b489` |
| Registry | `docs/PROJECT-RELATIONSHIPS.yaml` |

## This project

| Field | Value |
|-------|-------|
| id | `CoOps-Platform` |
| ownership | `ops-platform` |
| role | ops API submodule |
| Registry checkpoint | `10450cd` (parent YAML lag) |
| Tip | see `docs/HANDOVER.md` |

## Relationships

| id | Type | Status | Notes |
|----|------|--------|-------|
| `rel-parent-coops` | COMPOSITION | CONFIRMED | Parent gitlink still `52150ea` |
| `rel-runtime-coops-shared` | RUNTIME_DEPENDENCY | CONFIRMED | Mount tip may be `073dd8f`+ |
| `rel-runtime-gateway-backends` | RUNTIME_DEPENDENCY | CONFIRMED | `/api/ops` — verify `:8003` independently |
| Astryx / DS | OPTIONAL_PACKAGE | N/A | API-only |

## Consumers

Gateway `/api/ops/*` · Dashboard ontology/CoOps pages · health-aggregator

## XPN-001

See `AGENTS.md` and `docs/XPN-001-COOPS-OPS-ADVANCE-2026-12-04.md`.
