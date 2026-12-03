"""BUSINESS Ontology 검증 통계 — 계약 분석·결재 대기 집계."""
from __future__ import annotations

import json
import logging
import re
from collections import Counter
from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.business import Approval, ContractAnalysisRecord
from schemas.ontology_dashboard import (
    HighRiskBrief,
    OntologyDomainSlice,
    OntologyErrorBucket,
    OntologyStatsResponse,
)

log = logging.getLogger("services.ontology_stats")

_CODE_RE = re.compile(
    r"\b([A-Z]{2,10}-(?:STR|SEM|SYN|FMT|DEP|SEC|BUS|POL|COS|SVG|POLY)-?\d+)\b",
)
_HIGH_RISK = ("high", "critical")
_HIGH_RISK_LIMIT = 20
_FAIL_SAMPLE_LIMIT = 200


def _utc_today_floor() -> datetime:
    n = datetime.now(timezone.utc)
    return n.replace(hour=0, minute=0, second=0, microsecond=0)


def _extract_codes(text: str | None) -> list[str]:
    if not text:
        return []
    return [m.group(1) for m in _CODE_RE.finditer(text)]


def _codes_from_errors_json(raw: str | None) -> list[str]:
    if not raw:
        return []
    try:
        parsed = json.loads(raw)
    except (TypeError, ValueError):
        return _extract_codes(raw) or ["ONT-BUS-UNSPEC"]
    if isinstance(parsed, list):
        codes: list[str] = []
        for item in parsed:
            if isinstance(item, dict):
                code = item.get("code")
                if isinstance(code, str) and code.strip():
                    codes.append(code.strip())
                    continue
                msg = item.get("message")
                found = _extract_codes(str(msg if msg is not None else item))
                codes.extend(found if found else ["ONT-BUS-UNSPEC"])
            elif isinstance(item, str):
                found = _extract_codes(item)
                codes.extend(found if found else ["ONT-BUS-UNSPEC"])
            else:
                codes.append("ONT-BUS-UNSPEC")
        return codes or ["ONT-BUS-UNSPEC"]
    return _extract_codes(str(parsed)) or ["ONT-BUS-UNSPEC"]


def _dedupe_high_risk(rows: list) -> list[HighRiskBrief]:
    """Keep newest row per contract_number (rows must be newest-first)."""
    seen: set[str] = set()
    out: list[HighRiskBrief] = []
    for row in rows:
        cn = str(row.contract_number or "").strip()
        if not cn or cn in seen:
            continue
        seen.add(cn)
        out.append(
            HighRiskBrief(
                contract_number=cn,
                risk_level=str(row.risk_level),
                ontology_passed=bool(row.ontology_passed),
            ),
        )
        if len(out) >= _HIGH_RISK_LIMIT:
            break
    return out


async def build_business_ontology_stats(db: AsyncSession) -> OntologyStatsResponse:
    start = _utc_today_floor()

    total = int(
        await db.scalar(
            select(func.count())
            .select_from(ContractAnalysisRecord)
            .where(ContractAnalysisRecord.created_at >= start),
        )
        or 0,
    )
    passed = int(
        await db.scalar(
            select(func.count())
            .select_from(ContractAnalysisRecord)
            .where(
                ContractAnalysisRecord.created_at >= start,
                ContractAnalysisRecord.ontology_passed.is_(True),
            ),
        )
        or 0,
    )

    # Empty day: treat as fully green (no failures observed), flag is_empty.
    is_empty = total == 0
    if is_empty:
        pr = 1.0
        top: list[OntologyErrorBucket] = []
    else:
        pr = round(passed / total, 4)
        fail_rows = (
            (
                await db.execute(
                    select(ContractAnalysisRecord.ontology_errors_json)
                    .where(
                        ContractAnalysisRecord.created_at >= start,
                        ContractAnalysisRecord.ontology_passed.is_(False),
                    )
                    .limit(_FAIL_SAMPLE_LIMIT),
                )
            )
            .scalars()
            .all()
        )
        code_counter: Counter[str] = Counter()
        for raw in fail_rows:
            for c in _codes_from_errors_json(raw):
                code_counter[c] += 1
        top = [
            OntologyErrorBucket(
                code=c,
                count=n,
                message="최근 실패 계약 분석에서 추출",
            )
            for c, n in code_counter.most_common(8)
        ]

    hi_rows = (
        await db.execute(
            select(
                ContractAnalysisRecord.contract_number,
                ContractAnalysisRecord.risk_level,
                ContractAnalysisRecord.ontology_passed,
            )
            .where(ContractAnalysisRecord.risk_level.in_(_HIGH_RISK))
            .order_by(ContractAnalysisRecord.created_at.desc())
            .limit(_HIGH_RISK_LIMIT * 4),
        )
    ).all()
    high_risk = _dedupe_high_risk(list(hi_rows))

    pending = int(
        await db.scalar(
            select(func.count())
            .select_from(Approval)
            .where(
                Approval.status == "pending",
                Approval.finalized.is_(False),
            ),
        )
        or 0,
    )

    now = datetime.now(timezone.utc).isoformat()
    slice_self = OntologyDomainSlice(
        domain="business",
        today_validations=total,
        pass_rate=float(pr),
        top_errors=top,
    )
    log.debug(
        "ontology_stats empty=%s total=%s passed=%s pending=%s high_risk=%s",
        is_empty,
        total,
        passed,
        pending,
        len(high_risk),
    )
    return OntologyStatsResponse(
        domain="business",
        today_validations=total,
        pass_rate=float(pr),
        top_errors=top,
        generated_at=now,
        service="coops",
        domains_detail=[slice_self],
        high_risk_contracts=high_risk,
        pending_approvals=pending,
        is_empty=is_empty,
    )
