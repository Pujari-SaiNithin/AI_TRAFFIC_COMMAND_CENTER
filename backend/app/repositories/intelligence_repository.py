from sqlalchemy.orm import Session

from app.models.incident_intelligence import (
    IncidentIntelligence
)


class IntelligenceRepository:

    @staticmethod
    def create(
        db: Session,
        intelligence_data: dict
    ):

        intelligence = (
            IncidentIntelligence(
                **intelligence_data
            )
        )

        db.add(
            intelligence
        )

        db.commit()

        db.refresh(
            intelligence
        )

        return intelligence