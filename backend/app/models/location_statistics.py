from sqlalchemy import (
    Column,
    String,
    Float
)

from app.models.base import Base


class LocationStatistics(Base):

    __tablename__ = "location_statistics"

    zone = Column(
        String(100),
        primary_key=True
    )

    junction = Column(
        String(255),
        primary_key=True
    )

    police_station = Column(
        String(255),
        primary_key=True
    )

    historical_incidents = Column(
        Float
    )

    historical_accidents = Column(
        Float
    )

    historical_breakdowns = Column(
        Float
    )

    historical_construction = Column(
        Float
    )

    road_closure_events = Column(
        Float
    )

    risk_index = Column(
        Float
    )