from sqlalchemy import (
    Column,
    BigInteger,
    String,
    Float,
    DateTime
)

from datetime import datetime

from app.models.base import Base


class DispatchAssignment(Base):

    __tablename__ = "dispatch_assignments"

    id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    incident_id = Column(
        BigInteger
    )

    dispatch_station = Column(
        String(255)
    )

    station_risk = Column(
        Float
    )

    estimated_dispatch_minutes = Column(
        Float
    )

    dispatch_status = Column(
        String(50),
        default="ASSIGNED"
    )

    assigned_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    dispatched_at = Column(
        DateTime,
        nullable=True
    )

    arrived_at = Column(
        DateTime,
        nullable=True
    )

    resolved_at = Column(
        DateTime,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )