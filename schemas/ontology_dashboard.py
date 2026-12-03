"""대시보드용 BUSINESS Ontology 통계 응답 (ops 도메인)."""
from __future__ import annotations

from pydantic import BaseModel, Field


class OntologyErrorBucket(BaseModel):
    code: str = Field(description="오류 코드 또는 요약 라벨")
    count: int = Field(ge=0)
    message: str = ""


class OntologyDomainSlice(BaseModel):
    domain: str
    today_validations: int = Field(ge=0)
    pass_rate: float = Field(ge=0, le=1)
    top_errors: list[OntologyErrorBucket] = Field(default_factory=list)


class HighRiskBrief(BaseModel):
    contract_number: str
    risk_level: str
    ontology_passed: bool


class OntologyStatsResponse(BaseModel):
    domain: str = Field(default="business")
    today_validations: int = Field(ge=0)
    pass_rate: float = Field(ge=0, le=1)
    top_errors: list[OntologyErrorBucket]
    generated_at: str = ""
    service: str = Field(default="coops")
    domains_detail: list[OntologyDomainSlice] = Field(
        default_factory=list,
        description="도메인별 슬라이스 (OntologyMonitor용)",
    )
    high_risk_contracts: list[HighRiskBrief] = Field(
        default_factory=list,
        description="risk_level ∈ {high, critical} 최근 분석 샘플 (계약번호 중복 제거)",
    )
    pending_approvals: int = Field(ge=0, default=0)
    is_empty: bool = Field(
        default=False,
        description="금일 분석 건수 0 — pass_rate=1.0 은 실패 미관측을 의미",
    )
