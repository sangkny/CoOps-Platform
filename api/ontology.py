"""
Ontology 대시보드 통계 (BUSINESS / ops).

GET /api/v1/ontology/stats — 일간 계약 분석 검증 건수·통과율·결재 대기·고위험 샘플

Authorization posture (dashboard contract, aligned with MEDI ontology stats):
- No Authorization header → allow (internal gateway / dashboard read).
- Valid Bearer → allow; caller identity logged at debug.
- Malformed / invalid Bearer → 401 (do not silently ignore bad tokens).
"""
from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from auth.dependencies import http_bearer
from auth.jwt_handler import verify_token_payload
from database import get_db
from schemas.ontology_dashboard import OntologyStatsResponse
from services.ontology_stats_service import build_business_ontology_stats

log = logging.getLogger("api.ontology")
router = APIRouter()


async def ontology_stats_caller(
    creds: HTTPAuthorizationCredentials | None = Depends(http_bearer),
) -> dict[str, str] | None:
    """Public-read with strict rejection of invalid credentials."""
    if creds is None or not (creds.credentials or "").strip():
        return None
    try:
        payload = verify_token_payload(creds.credentials)
        if str(payload.get("typ", "access")) == "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="access token이 아닙니다.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return {
            "user_id": str(payload.get("sub", "")),
            "role": str(payload.get("role", "")),
        }
    except HTTPException:
        raise
    except (ValueError, KeyError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="유효하지 않은 Bearer 토큰입니다.",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None


@router.get(
    "/stats",
    response_model=OntologyStatsResponse,
    summary="Ontology 일간 통계 (business)",
    responses={
        401: {"description": "Bearer 토큰이 있으나 유효하지 않음"},
        503: {"description": "집계용 DB 조회 실패"},
    },
)
async def ontology_stats(
    db: AsyncSession = Depends(get_db),
    caller: dict[str, str] | None = Depends(ontology_stats_caller),
) -> OntologyStatsResponse:
    if caller:
        log.debug(
            "ontology_stats caller user_id=%s role=%s",
            caller.get("user_id"),
            caller.get("role"),
        )
    try:
        return await build_business_ontology_stats(db)
    except HTTPException:
        raise
    except Exception as exc:
        log.exception("ontology_stats aggregation failed: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "error": "ontology_stats_unavailable",
                "message": "BUSINESS ontology 통계를 집계할 수 없습니다.",
            },
        ) from exc
