from sqlalchemy import (
    Column,
    BigInteger,
    Float,
    String,
    ForeignKey,
    DateTime
)

from app.models.base import Base


class IncidentIntelligence(Base):

    __tablename__ = "incident_intelligence"

    id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    incident_id = Column(
        BigInteger,
        ForeignKey("incidents.id"),
        nullable=False
    )

    risk_score = Column(Float)
    risk_category = Column(String(50))

    closure_probability = Column(Float)

    impact_score = Column(Float)
    impact_category = Column(String(50))

    congestion_score = Column(Float)
    congestion_level = Column(String(50))

    escalation_probability = Column(Float)
    escalation_risk = Column(String(50))

    slow_resolution_probability = Column(Float)

    resolution_category = Column(
        String(50)
    )

    operational_priority = Column(
        String(50)
    )

    resource_recommendation = Column(
    String(255)
    )

    estimated_resolution_minutes = Column(
    Float
    )

    intelligence_generated_at = Column(
        DateTime
    )