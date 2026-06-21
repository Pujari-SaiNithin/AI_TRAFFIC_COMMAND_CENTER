from pydantic import BaseModel


class IntelligenceResponse(BaseModel):

    incident_id: int

    risk_score: float | None = None
    risk_category: str | None = None

    closure_probability: float | None = None

    impact_score: float | None = None
    impact_category: str | None = None

    congestion_score: float | None = None
    congestion_level: str | None = None

    escalation_probability: float | None = None
    escalation_risk: str | None = None

    slow_resolution_probability: float | None = None

    operational_priority: str

    resource_recommendation: str

    estimated_resolution_minutes: float

    class Config:

        from_attributes = True