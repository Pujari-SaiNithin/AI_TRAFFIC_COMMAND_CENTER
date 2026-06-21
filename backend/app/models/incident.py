from sqlalchemy import (
    Column,
    BigInteger,
    String,
    Float,
    Text,
    DateTime
)

from datetime import datetime

from app.models.base import Base



class Incident(Base):

    __tablename__ = "incidents"

    id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    event_type = Column(String(100))
    event_cause = Column(String(100))

    latitude = Column(Float)
    longitude = Column(Float)

    address = Column(Text)

    zone = Column(String(100))
    junction = Column(String(100))

    priority = Column(String(50))
    status = Column(String(50))

    start_datetime = Column(
        DateTime,
        default=datetime.utcnow
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )