from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.repositories.intelligence_query_repository import (
    IntelligenceQueryRepository
)

from app.repositories.dashboard_repository import (
    DashboardRepository
)

from app.services.overview_service import (
    OverviewService
)
from app.services.map_intelligence_service import (
    MapIntelligenceService
)

from app.repositories.dispatch_repository import (
    DispatchRepository
)

from app.services.command_center_service import (
    CommandCenterService
)

from app.services.event_intelligence_service import (
    EventIntelligenceService
)

from app.services.historical_event_intelligence_service import (
    HistoricalEventIntelligenceService
)

from app.services.planned_unplanned_intelligence_service import (
    PlannedUnplannedIntelligenceService
)

from app.services.temporal_intelligence_service import (
    TemporalIntelligenceService
)

from app.services.location_intelligence_service import (
    LocationIntelligenceService
)

router = APIRouter(
    prefix="/intelligence",
    tags=["Intelligence"]
)


@router.get("/high-priority")
def get_high_priority_incidents(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_high_priority(
            db
        )

    )


@router.get("/live-feed")
def get_live_feed(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_live_feed(
            db
        )

    )


@router.get("/attention-required")
def get_attention_required(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_attention_required(
            db
        )

    )


@router.get("/top-risks")
def get_top_risks(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_top_risks(
            db
        )

    )


@router.get("/dashboard")
def get_dashboard(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_dashboard_summary(
            db
        )

    )


@router.get("/zone-analysis")
def get_zone_analysis(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_zone_analysis(
            db
        )

    )


@router.get("/resource-summary")
def get_resource_summary(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_resource_summary(
            db
        )

    )


@router.get("/congestion-summary")
def get_congestion_summary(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_congestion_summary(
            db
        )

    )

@router.get("/hotspots")
def get_hotspots(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_hotspots(
            db
        )

    )


@router.get("/police-workload")
def get_police_workload(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_police_workload(
            db
        )

    )

@router.get("/risk-zones")
def get_risk_zones(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_risk_zones(
            db
        )

    )

@router.get("/resource-demand")
def get_resource_demand(
    db: Session = Depends(get_db)
):

    return (

        DashboardRepository
        .get_resource_demand(
            db
        )

    )

@router.get("/overview")
def get_overview(
    db: Session = Depends(get_db)
):

    return (

        OverviewService
        .get_overview(
            db
        )

    )

@router.get("/map")
def get_map_intelligence(
    db: Session = Depends(get_db)
):

    return (

        MapIntelligenceService
        .get_map_intelligence(
            db
        )

    )

@router.get("/dispatch-center")
def get_dispatch_center(
    db: Session = Depends(get_db)
):

    return (

        DispatchRepository
        .get_dispatch_center(
            db
        )

    )

@router.get("/command-center")
def get_command_center(
    db: Session = Depends(get_db)
):

    return (

        CommandCenterService
        .get_command_center(
            db
        )

    )

@router.get("/event-intelligence")
def get_event_intelligence(
    db: Session = Depends(get_db)
):

    return (

        EventIntelligenceService
        .get_event_intelligence(
            db
        )

    )

@router.get(
    "/historical-event-intelligence"
)
def get_historical_event_intelligence():

    return (

        HistoricalEventIntelligenceService
        .get_historical_event_intelligence()

    )

@router.get(
    "/planned-unplanned-intelligence"
)
def get_planned_unplanned_intelligence():

    return (

        PlannedUnplannedIntelligenceService
        .get_intelligence()

    )

@router.get(
    "/temporal-intelligence"
)
def get_temporal_intelligence():

    return (

        TemporalIntelligenceService
        .get_temporal_intelligence()

    )

@router.get("/map-incidents")
def get_map_incidents(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_map_incidents(
            db
        )

    )


@router.get("/map-incidents")
def get_map_incidents(
    db: Session = Depends(get_db)
):

    return (

        IntelligenceQueryRepository
        .get_map_incidents(
            db
        )

    )

@router.get("/map-hotspots")
def get_map_hotspots(
    db: Session = Depends(get_db)
):

    return (

        LocationIntelligenceService
        .get_hotspot_locations(
            db
        )

    )