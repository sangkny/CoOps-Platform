"""
Ontology 대시보드 통계 (BUSINESS / ops).

GET /api/v1/ontology/stats — 일간 계약 분석 검증 건수·통과율·결재 대기·고위험 샘플
"""
import logging

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.ontology_dashboard import OntologyStatsResponse
from services.ontology_stats_service import build_business_ontology_stats

log = logging.getLogger("api.ontology")
router = APIRouter()


@router.get(
    "/stats",
    response_model=OntologyStatsResponse,
    summary="Ontology 일간 통계 (business)",
)
async def ontology_stats(
    db: AsyncSession = Depends(get_db),
) -> OntologyStatsResponse:
    return await build_business_ontology_stats(db)
