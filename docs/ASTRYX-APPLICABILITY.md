# Meta Astryx Applicability — CoOps-Platform

| Field | Status |
|-------|--------|
| Evaluation date | 2026-12-03 |
| Application type | FastAPI backend (API-only) |
| First-party web UI | **None** |
| Astryx adoption | **NOT_APPLICABLE — no forced migration** |
| `@mediiot/design-system` | Optional only if a future CoOps SPA is created; not required for API |
| Operator UI | Sibling `dashboard` (separate roadmap/release authority) |

## Rationale

CoOps-Platform publishes HTTP APIs (`/health`, `/api/v1/*`). Visual design-system
adoption (Astryx themes, keyboard nav chrome, light/dark contrast of SPA shells)
does not apply inside this repository. Product-specific status semantics
(approval states, ontology pass/fail, Stripe billing) remain API contracts.

## If a CoOps SPA is later approved

1. Prefer optional install of `@mediiot/design-system` / verified Astryx packages
2. Keep replaceable local theme fallback
3. Preserve CoOps branding, approval/ontology status colors, and charting choices
4. Verify contrast, responsive layout, keyboard navigation, and real workflows
5. Surface `version` + `git_sha` + `build_updated_at` from `/health` in the shell

Until then, continue the independent API roadmap without Astryx work.
