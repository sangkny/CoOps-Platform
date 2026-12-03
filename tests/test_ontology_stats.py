"""GET /api/v1/ontology/stats — BUSINESS 대시보드 집계 (Mock 0)."""
from __future__ import annotations

import json
import uuid
from datetime import date

import pytest
from httpx import AsyncClient
from sqlalchemy import select

from database import async_session_maker
from models.business import Approval, Contract, ContractAnalysisRecord
from services.ontology_stats_service import _codes_from_errors_json, _dedupe_high_risk


async def _seed_analysis(
    *,
    contract_number: str,
    risk_level: str,
    ontology_passed: bool,
    errors: list[str] | None = None,
) -> None:
    async with async_session_maker() as session:
        session.add(
            ContractAnalysisRecord(
                id=str(uuid.uuid4()),
                contract_number=contract_number,
                debate_output="seed",
                risk_level=risk_level,
                ontology_passed=ontology_passed,
                ontology_errors_json=json.dumps(errors or [], ensure_ascii=False),
            ),
        )
        await session.commit()


async def _seed_pending_approval() -> str:
    async with async_session_maker() as session:
        cn = f"CON-{date.today().strftime('%Y%m%d')}"
        existing = (
            await session.execute(
                select(Contract).where(Contract.contract_number == cn),
            )
        ).scalar_one_or_none()
        if existing is None:
            contract = Contract(
                id=str(uuid.uuid4()),
                contract_number=cn,
                title="ontology-stats seed",
                status="pending_approval",
            )
            session.add(contract)
            await session.flush()
            cid = contract.id
        else:
            cid = existing.id

        approval = Approval(
            id=str(uuid.uuid4()),
            contract_id=cid,
            assigned_approver_id="manager",
            requester_id="staff",
            request_date=date.today(),
            description="ontology-stats pending seed",
            status="pending",
            finalized=False,
        )
        session.add(approval)
        await session.commit()
        return approval.id


@pytest.mark.asyncio
async def test_ontology_stats_shape(client: AsyncClient) -> None:
    r = await client.get("/api/v1/ontology/stats")
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["domain"] == "business"
    assert body["service"] == "coops"
    assert isinstance(body["today_validations"], int)
    assert 0.0 <= float(body["pass_rate"]) <= 1.0
    assert isinstance(body["top_errors"], list)
    assert isinstance(body["high_risk_contracts"], list)
    assert isinstance(body["pending_approvals"], int)
    assert "is_empty" in body
    assert body.get("generated_at")
    assert isinstance(body.get("domains_detail"), list)


@pytest.mark.asyncio
async def test_ontology_stats_reflects_seeded_rows(client: AsyncClient) -> None:
    await _seed_analysis(
        contract_number="CON-20990101",
        risk_level="high",
        ontology_passed=False,
        errors=["BUS-SEM-001 missing currency"],
    )
    await _seed_analysis(
        contract_number="CON-20990101",
        risk_level="critical",
        ontology_passed=False,
        errors=["BUS-SEM-001 missing currency"],
    )
    await _seed_analysis(
        contract_number="CON-20990102",
        risk_level="low",
        ontology_passed=True,
        errors=[],
    )
    await _seed_pending_approval()

    r = await client.get("/api/v1/ontology/stats")
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["today_validations"] >= 2
    assert body["pending_approvals"] >= 1
    assert body["is_empty"] is False
    hi = body["high_risk_contracts"]
    hi_nums = [row["contract_number"] for row in hi]
    assert "CON-20990101" in hi_nums
    # Newest-first dedupe: contract appears once
    assert hi_nums.count("CON-20990101") == 1
    codes = {e["code"] for e in body["top_errors"]}
    assert "BUS-SEM-001" in codes


@pytest.mark.asyncio
async def test_ontology_stats_rejects_invalid_bearer(client: AsyncClient) -> None:
    r = await client.get(
        "/api/v1/ontology/stats",
        headers={"Authorization": "Bearer not-a-jwt"},
    )
    assert r.status_code == 401, r.text


@pytest.mark.asyncio
async def test_ontology_stats_allows_valid_staff_token(client: AsyncClient) -> None:
    tok = await client.post(
        "/api/v1/auth/token",
        data={"username": "staff", "password": "staff123"},
    )
    assert tok.status_code == 200, tok.text
    access = tok.json()["access_token"]
    r = await client.get(
        "/api/v1/ontology/stats",
        headers={"Authorization": f"Bearer {access}"},
    )
    assert r.status_code == 200, r.text
    assert r.json()["domain"] == "business"


@pytest.mark.asyncio
async def test_health_exposes_build_metadata(client: AsyncClient) -> None:
    r = await client.get("/health")
    assert r.status_code == 200, r.text
    body = r.json()
    assert "version" in body
    assert "git_sha" in body
    assert "build_updated_at" in body


def test_codes_from_errors_json_unit() -> None:
    assert _codes_from_errors_json('["BUS-SEM-001 x"]') == ["BUS-SEM-001"]
    assert _codes_from_errors_json("not-json") == ["ONT-BUS-UNSPEC"]
    assert _codes_from_errors_json(None) == []
    assert _codes_from_errors_json('[{"code":"BUS-POL-2","message":"x"}]') == ["BUS-POL-2"]


def test_dedupe_high_risk_keeps_newest_first() -> None:
    class Row:
        def __init__(self, cn: str, risk: str, passed: bool) -> None:
            self.contract_number = cn
            self.risk_level = risk
            self.ontology_passed = passed

    rows = [
        Row("CON-20990101", "critical", False),
        Row("CON-20990101", "high", True),
        Row("CON-20990103", "high", False),
    ]
    out = _dedupe_high_risk(rows)
    assert [x.contract_number for x in out] == ["CON-20990101", "CON-20990103"]
    assert out[0].risk_level == "critical"
