from app.db.database import engine

from app.models.base import Base

from app.models.incident import Incident

from app.models.incident_intelligence import (
    IncidentIntelligence
)

from app.models.dispatch_assignment import (
    DispatchAssignment
)


def create_tables():

    Base.metadata.create_all(
        bind=engine
    )


if __name__ == "__main__":

    create_tables()

    print(
        "Tables Created Successfully"
    )