# XPN-001 — CoOps operational advance (advisory)

**From:** ops-platform / CoOps-Platform  
**To:** parent-platform (Dashboard + registry owners)  
**Date:** 2026-12-04  
**Portfolio:** completes `PORTFOLIO-ARCH-2026-12-03.2` → adopt `PORTFOLIO-ARCH-2026-12-04.1` locally  
**Parent tip observed:** `c97f66a` (read-only)

## Intent (one paragraph)

CoOps publishes additive consumer fixtures for `GET /api/v1/ontology/stats`
(`is_empty`, 401-on-bad-bearer), a non-breaking `GET /api/v1/notifications/inbox/summary`
badge API, and enriched Stripe `/status` readiness flags without live charges.
Parent may refresh registry `published_checkpoint` and gitlink on approval; **no
auto gitlink**. Dashboard can consume fixtures under `docs/consumer-fixtures/ontology-stats/`.

## Change class

| Change | Breaking? |
|--------|-----------|
| Ontology fixtures + smoke/stability scripts | No |
| `GET .../notifications/inbox/summary` | No (additive) |
| Stripe `/status` extra fields | No (additive; prior fields retained) |

## Ask

1. Dashboard: wire ontology contract using fixtures/README (consumer E2E).  
2. Optional registry note: CoOps tip advanced past `10450cd` (advisory).  
3. No peer edits from CoOps agents.
