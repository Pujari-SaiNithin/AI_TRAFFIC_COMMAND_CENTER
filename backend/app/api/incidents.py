from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.models.incident import Incident

from app.schemas.incident import (
    IncidentCreate,
    IncidentResponse
)

from app.services.model_loader import (
    ModelLoader
)

from app.services.intelligence_orchestrator import (
    IntelligenceOrchestrator
)

from app.repositories.intelligence_repository import (
    IntelligenceRepository
)

from app.repositories.dispatch_assignment_repository import (
    DispatchAssignmentRepository
)

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"]
)


@router.post("/")
def create_incident(
    incident: IncidentCreate,
    db: Session = Depends(get_db)
):

    # ----------------------------------
    # SAVE INCIDENT
    # ----------------------------------

    db_incident = Incident(

        event_type=incident.event_type,
        event_cause=incident.event_cause,

        latitude=incident.latitude,
        longitude=incident.longitude,

        address=incident.address,

        zone=incident.zone,
        junction=incident.junction,

        priority=incident.priority,
        status=incident.status

    )

    db.add(db_incident)

    db.commit()

    db.refresh(db_incident)

    # ----------------------------------
    # LOAD ML MODELS
    # ----------------------------------

    ModelLoader.load_models()

    # ----------------------------------
    # GENERATE INTELLIGENCE
    # ----------------------------------

    intelligence = (
        IntelligenceOrchestrator
        .generate(
            db_incident,
            db
        )
    )

    # ----------------------------------
    # SAVE INTELLIGENCE
    # ----------------------------------

    intelligence_record = {

        "incident_id":
        db_incident.id,

        "risk_score":
        intelligence[
            "risk_score"
        ],

        "risk_category":
        intelligence[
            "risk_category"
        ],

        "escalation_probability":
        intelligence[
            "escalation_probability"
        ],

        "slow_resolution_probability":
        intelligence[
            "slow_resolution_probability"
        ],

        "resolution_category":
        intelligence[
            "resolution_category"
        ],

        "congestion_score":
        intelligence[
            "congestion_score"
        ],

        "congestion_level":
        intelligence[
            "congestion_level"
        ],

        "operational_priority":
        intelligence[
            "operational_priority"
        ],

        "resource_recommendation":
        intelligence[
            "resource_recommendation"
        ],

        "estimated_resolution_minutes":
        intelligence[
            "estimated_resolution_minutes"
        ],

        "intelligence_generated_at":
        datetime.utcnow()

    }

    saved_intelligence = (
        IntelligenceRepository
        .create(
            db,
            intelligence_record
        )
    )
    dispatch_assignment = (

        DispatchAssignmentRepository
        .create(

            db,

            {

                "incident_id":
                db_incident.id,

                "dispatch_station":
                intelligence[
                    "dispatch_station"
                ],

                "station_risk":
                intelligence[
                "station_risk"
                ],

                "estimated_dispatch_minutes":
                intelligence[
                    "estimated_dispatch_minutes"
                ],

                "dispatch_status":
                "ASSIGNED"

            }

        )

    )

    # ----------------------------------
    # API RESPONSE
    # ----------------------------------

    return {

        "incident_id":
        db_incident.id,

        "intelligence_id":
        saved_intelligence.id,

        "risk_score":
        intelligence[
            "risk_score"
        ],

        "risk_category":
        intelligence[
            "risk_category"
        ],

        "operational_priority":
        intelligence[
            "operational_priority"
        ],

        "resolution_category":
        intelligence[
            "resolution_category"
        ],

        "congestion_score":
        intelligence[
            "congestion_score"
        ],

        "congestion_level":
        intelligence[
            "congestion_level"
        ],

        "escalation_probability":
        intelligence[
            "escalation_probability"
        ],

        "slow_resolution_probability":
        intelligence[
            "slow_resolution_probability"
        ],

        "resource_recommendation":
        intelligence[
            "resource_recommendation"
        ],

        "estimated_resolution_minutes":
        intelligence[
            "estimated_resolution_minutes"
        ],

        "dispatch_station":
        intelligence[
            "dispatch_station"
        ],

        "station_risk":
        intelligence[
            "station_risk"
        ],

        "estimated_dispatch_minutes":
        intelligence[
            "estimated_dispatch_minutes"
        ]

    }


@router.get("/")
def get_incidents(
    db: Session = Depends(get_db)
):

    return db.query(
        Incident
    ).all()