# CoOps-Platform Roadmap

> Updated: 2026-12-03

## Completed (published on `main`)

- Phase 1 workflow + BUSINESS Ontology/Lore
- SaaS billing/quota (C-4..C-6), Stripe B-7 R2/R3
- Content agents (Video/SNS/Investor)
- Notifications inbox + retention (E R1–R3)
- Four-agent approval decision + audit lore (`1b18cce`)
- Ontology stats API + build metadata (`71e4bb9` … tip `10450cd`)

## Checkpoint 2026-12-03 (reliability)

- Investigate zero-byte truncations; add integrity gate (`scripts/check_tracked_file_integrity.*`)
- Harden ontology stats (dedupe, empty-state `is_empty`, invalid Bearer → 401, DB → 503)
- Docker restart recovery + shared-libraries `b1b945c`/`073dd8f` compatibility evidence
- Document gateway 502 / medi-iot restart as parent-side (observe-only)

## Checkpoint 2026-12-03 (portfolio alignment)

- Align to `PORTFOLIO-ARCH-2026-12-03.1` @ `2979208…`
- Local Mermaid + `PARENT-PLATFORM-REFERENCE` + XPN-001 in `AGENTS.md`
- Discrepancy report for parent owner (gitlink/registry lag)
- CoOps-owned ontology contract smoke script (dashboard E2E remains consumer-side)

## Checkpoint 2026-12-04 (ops advance)

- Adopt portfolio `…03.2` / `…04.1`
- Stability + ontology auth matrix verified
- Consumer fixtures for Dashboard + XPN-001 advisory
- `inbox/summary` + Stripe status readiness (no live charges)

## Next approved product tasks

1. Dashboard CoOps page E2E using `docs/consumer-fixtures/ontology-stats/` (dashboard repo)
2. Optional: inject `GIT_SHA`/`BUILD_UPDATED_AT` into compose `coops-api` env (parent — needs authorization)
3. Continue Stripe portal/metered dry-path ops polish without live charges
4. Astryx only if/when a CoOps-owned SPA is introduced — reuse `@mediiot/design-system` optionally

## Explicit non-goals

- Mandatory dependency on EyeCare / LOOKSCAN / peer clones for runtime
- Equating GitHub push with production release
- Forced Meta Astryx migration on API services
- Blind restore of dirty peer / shared-libraries worktrees
