# CoOps-Platform Architecture

> Updated: 2026-12-03 · Service: `coops` · Domain: BUSINESS

## Role

Independent ops/business automation API: contracts, approvals (Ontology + Lore),
billing/Stripe, content agents, notifications. Consumed by the parent gateway as
`/api/ops/*` and by `dashboard` CoOps / OntologyMonitor pages.

## Boundaries

| Concern | Ownership |
|---------|-----------|
| BUSINESS ontology rules | `shared-libraries/ontology` (runtime mount; not a mandatory product clone) |
| SaaS billing helpers | `shared-libraries/saas` |
| Product routes / ORM / alembic | this repository |
| Parent compose / gateway | `projects/docker-compose.dev.yml` (COMPOSITION only) |
| Clinical / LOOKSCAN | out of scope (read-only peer) |

## API surface (selected)

- `GET /health` — status, `version`, `git_sha`, `build_updated_at`
- `GET /api/v1/ontology/stats` — business pass-rate, pending approvals, high-risk sample
- Approvals / contracts / billing / stripe / notifications / content agents

## UI

This repository is **API-only**. There is no first-party web SPA to migrate to
Meta Astryx. Operator UI lives in the sibling `dashboard` (separate release authority).

## Build metadata

Inject via environment (compose/CI):

- `GIT_SHA`
- `BUILD_UPDATED_AT` (ISO-8601)
- `VERSION` / settings `version` (default `0.1.0`)
