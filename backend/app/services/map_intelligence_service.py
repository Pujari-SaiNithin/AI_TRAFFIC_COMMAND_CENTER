from app.repositories.dashboard_repository import (
    DashboardRepository
)

from app.repositories.intelligence_query_repository import (
    IntelligenceQueryRepository
)

from app.services.alert_engine import (
    AlertEngine
)


class MapIntelligenceService:

    @staticmethod
    def get_map_intelligence(
        db
    ):

        hotspots = (

            DashboardRepository
            .get_hotspots(
                db,
                limit=20
            )

        )

        risk_zones = (

            DashboardRepository
            .get_risk_zones(
                db
            )

        )

        police_workload = (

            DashboardRepository
            .get_police_workload(
                db,
                limit=20
            )

        )

        attention_required = (

            IntelligenceQueryRepository
            .get_attention_required(
                db
            )

        )

        resource_demand = (

            DashboardRepository
            .get_resource_demand(
                db
            )

        )

        dashboard = (

            DashboardRepository
            .get_dashboard_summary(
                db
            )

        )

        alerts = (

            AlertEngine
            .generate_alerts(

                dashboard,

                resource_demand,

                hotspots,

                attention_required

            )

        )

        return {

            "hotspots":
            hotspots,

            "risk_zones":
            risk_zones,

            "police_workload":
            police_workload,

            "attention_required":
            attention_required,

            "alerts":
            alerts

        }
    
    