# Parent / portfolio reference — CoOps-Platform

Canonical portfolio (read-only peer; **no forced sync**):

| Field | Value |
|-------|-------|
| Repository | `sangkny/projects` |
| Revision | `PORTFOLIO-ARCH-2026-12-03.1` |
| Published SHA | `297920876882772beb6f08ce8f3e76b28566b489` |
| Registry | `docs/PROJECT-RELATIONSHIPS.yaml` |
| Narrative | `docs/PORTFOLIO-ARCHITECTURE.md` |

## This project in the portfolio

| Field | Value |
|-------|-------|
| id | `CoOps-Platform` |
| ownership | `ops-platform` |
| role | ops API submodule |
| Portfolio checkpoint (registry) | `10450cd` |
| This repo tip (may advance) | see `docs/HANDOVER.md` |

## Relationships (CoOps-relevant)

| id | Type | Provider → Consumer | Status | Verification |
|----|------|---------------------|--------|--------------|
| `rel-parent-coops` | COMPOSITION | CoOps → projects (git submodule) | CONFIRMED | `.gitmodules` path present; parent gitlink **still** `52150ea` (lag vs tip) |
| `rel-runtime-coops-shared` | RUNTIME_DEPENDENCY | shared-libraries → CoOps | CONFIRMED | compose mount + imports (`auth`, `saas`, `ontology`, `notifications`, `observability`, `agents`, `events`) |
| `rel-runtime-gateway-backends` | RUNTIME_DEPENDENCY | parent nginx `/api/ops` → coops | CONFIRMED (infra) | `:8090/api/ops/health` 200 observed 2026-12-03; CoOps also independently on `:8003` |
| Design System / Astryx | OPTIONAL_PACKAGE | shared → * | N/A for CoOps API | **NOT_APPLICABLE** — no SPA |

## Consumers (outside CoOps ownership)

- Parent `api-gateway` (`/api/ops/*`)
- Parent `dashboard` CoOps / OntologyMonitor pages (HTTP client)
- Parent `health-aggregator` (`BACKEND_OPS_URL`)

## Change notification (XPN-001)

See `AGENTS.md`. CoOps **must notify** parent / shared consumers on breaking `/api/v1` or alembic contract changes. CoOps **expects** notification from shared-libraries on auth/policy or export breaks.

Discrepancies for parent owner: `docs/PORTFOLIO-DISCREPANCIES.md`.
