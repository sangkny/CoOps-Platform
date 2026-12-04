# CoOps-Platform Architecture

> Updated: 2026-12-03 · Service: `coops` · Domain: BUSINESS  
> Portfolio: adopt `PORTFOLIO-ARCH-2026-12-03.2` (completed by `PORTFOLIO-ARCH-2026-12-04.1`)  
> Detail: [PARENT-PLATFORM-REFERENCE.md](PARENT-PLATFORM-REFERENCE.md) · Contracts: [API-CONTRACTS.md](API-CONTRACTS.md)  
> Consumer fixtures: [consumer-fixtures/ontology-stats/README.md](consumer-fixtures/ontology-stats/README.md)

## Role

**ops-platform** ownership — independent ops/business automation API (contracts, approvals + BUSINESS Ontology/Lore, billing/Stripe, content agents, notifications). Parent COMPOSITION submodule; not a clinical or SkinAI/LookScan runtime participant.

## Portfolio relationships (Mermaid)

```mermaid
flowchart TB
  subgraph PARENT["projects COMPOSITION"]
    GW["api-gateway :8090"]
    DASH[dashboard]
    HA[health-aggregator]
  end
  SL["shared-libraries\nRUNTIME_DEPENDENCY"]
  CO["CoOps-Platform\nops-platform"]
  PARENT -->|COMPOSITION gitlink| CO
  SL -->|PYTHONPATH mount| CO
  GW -->|"/api/ops/*"| CO
  DASH -->|ontology/ops HTTP| CO
  HA -->|BACKEND_OPS_URL /health| CO
  CO -.->|"NOT_APPLICABLE"| AX[Astryx / Design System]
```

## Boundaries

| Concern | Ownership |
|---------|-----------|
| Product routes / ORM / alembic | this repository (`ops-platform`) |
| BUSINESS ontology rules / auth / saas helpers | `shared-libraries` via compose mount (RUNTIME_DEPENDENCY) |
| Parent compose / gateway / dashboard | `projects` (COMPOSITION / infra) |
| Clinical / LOOKSCAN / SkinAI | out of scope |
| Tracked-file integrity | `scripts/check_tracked_file_integrity.{sh,py}` |

## API surface (selected)

- `GET /health` — `version`, `git_sha`, `build_updated_at`, DB ping
- `GET /api/v1/ontology/stats` — BUSINESS aggregate (`is_empty`, auth posture)
- Approvals / contracts / billing / stripe / notifications / content agents

## Reliability

- Independently verifiable on `:8003` even if gateway/MEDI fail.
- Truncation gate before publish; never blind-restore dirty WIP.

## UI / Astryx

**API-only.** Astryx and `@mediiot/design-system` are **NOT_APPLICABLE** (optional portfolio packages elsewhere; no forced migration).

## Build metadata

Env: `GIT_SHA`, `BUILD_UPDATED_AT`, settings `version` (default `0.1.0`).
