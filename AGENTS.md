# CoOps-Platform — agent operating instructions

## Portfolio alignment

- Canonical portfolio: adopt **`PORTFOLIO-ARCH-2026-12-03.2`** (completed by **`PORTFOLIO-ARCH-2026-12-04.1`** on parent).
- Local map: `docs/PARENT-PLATFORM-REFERENCE.md`, `docs/ARCHITECTURE.md`.
- Ownership: **ops-platform**. Do not absorb EyeCare/LookScan/SkinAI/audit runtimes.
- Latest XPN note: `docs/XPN-001-COOPS-OPS-ADVANCE-2026-12-04.md`.

## XPN-001 — cross-project change notification

Lightweight; **no forced sync**, **no peer-repo edits**, **no automatic gitlink updates**.

### When CoOps is the provider (notify consumers)

Triggers: breaking `/api/v1` or `/health` contract · alembic that changes shared DB assumptions · removal of gateway-facing routes.

Steps:

1. Record a one-paragraph intent in `docs/` (handover or API-CONTRACTS).
2. Tell parent-platform owner (issue/chat). Parent updates `PROJECT-RELATIONSHIPS.yaml` if portfolio-visible.
3. Wait for ack/defer; do not edit `projects`, `shared-libraries`, EyeCare, or dashboard.

### When CoOps is the consumer (expect / react)

- shared-libraries: auth/policy or export breaks → verify imports; defer Design System (N/A).
- Parent gateway/compose: route/upstream changes → keep `:8003` independent verification green.

### Forbidden

- Automatic submodule pointer updates  
- Peer repository modifications from this agent  
- Clinical merges / EyeCare edits  
- Mandatory Astryx or Design System adoption  
- New runtime dependencies via documentation alone  

## Verification posture

- Distinguish **CONFIRMED implementation** (code in this repo) from **verified runtime integration** (gateway/dashboard observed).
- Prefer local `coops-api-dev` pytest; cloud full suite is **CI_DEFERRED**.
- Run `python scripts/check_tracked_file_integrity.py . HEAD` before staging/publish.
