# Portfolio discrepancies — report to parent architecture owner

**Canonical:** `PORTFOLIO-ARCH-2026-12-03.1` @ `297920876882772beb6f08ce8f3e76b28566b489`  
**Reporter:** CoOps-Platform (`ops-platform`) · Host MEDIIOT-SKLEE · 2026-12-03

| # | Item | Portfolio says | Actual (this environment) | Class |
|---|------|----------------|---------------------------|-------|
| 1 | CoOps published checkpoint | `10450cd` in YAML / narrative | GitHub/CoOps tip advanced through reliability (`c8d5b6e`+); feature floor still includes `10450cd` ancestry | **DOCUMENTED lag** — parent registry refresh candidate (no auto gitlink) |
| 2 | Parent gitlink | pinned; candidate → `10450cd` | `projects` tree still `160000` → `52150ea` | **CONFIRMED lag** — needs separate parent approval |
| 3 | shared-libraries mount tip | checkpoint `b1b945c` | Runtime mount tip `073dd8f` (successor); CoOps import-smoke OK | **CONFIRMED** successor; not a CoOps defect |
| 4 | Gateway `/api/ops` | CONFIRMED compose | Verified runtime 200 **after** earlier 502 during medi-iot restart storm | Distinguish: **CONFIRMED implementation** vs **transient runtime** |
| 5 | Astryx / Design System | OPTIONAL_PACKAGE portfolio-wide | CoOps API-only → **NOT_APPLICABLE** (no forced adoption) | Aligned |
| 6 | SkinAI / LookScan / EyeCare clinical | N/A to CoOps | No code paths | Aligned |

## Outstanding integration risks

1. Parent gitlink far behind published CoOps tip → compose builders using submodule pin alone get stale code.  
2. Gateway health still couples to peer upstream DNS (medi-iot); CoOps independent path `:8003` remains the ops-platform verify target.  
3. Dashboard may not yet consume `is_empty` / 401-on-bad-bearer ontology contract (consumer-side E2E outstanding).

## Ask of parent owner

1. Refresh `PROJECT-RELATIONSHIPS.yaml` `published_checkpoint` for CoOps when ready (advisory).  
2. Decide gitlink bump `52150ea` → approved tip (separate change; XPN-001).  
3. No peer edits requested from CoOps agents.
