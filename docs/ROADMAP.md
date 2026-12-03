# CoOps-Platform Roadmap

> Updated: 2026-12-03

## Completed (published on `main`)

- Phase 1 workflow + BUSINESS Ontology/Lore
- SaaS billing/quota (C-4..C-6), Stripe B-7 R2/R3
- Content agents (Video/SNS/Investor)
- Notifications inbox + retention (E R1–R3)
- Four-agent approval decision + audit lore (`1b18cce`)

## Checkpoint 2026-12-03

- Restore accidental local truncations (do not publish)
- Ship missing `GET /api/v1/ontology/stats` wired since billing era
- Health/root build metadata (`version`, `git_sha`, `build_updated_at`)
- Document Astryx: **not applicable** to this API repo

## Next approved product tasks

1. Stabilize `coops-api-dev` after ontology module landing; local pytest green
2. Optional: seed Stripe plan mappings smoke on running compose (already scripted)
3. Dashboard CoOps page end-to-end against live `/api/ops/api/v1/ontology/stats` (dashboard repo)
4. Astryx only if/when a CoOps-owned SPA is introduced — reuse `@mediiot/design-system` optionally

## Explicit non-goals

- Mandatory dependency on EyeCare / LOOKSCAN / peer clones for runtime
- Equating GitHub push with production release
- Forced Meta Astryx migration on API services
