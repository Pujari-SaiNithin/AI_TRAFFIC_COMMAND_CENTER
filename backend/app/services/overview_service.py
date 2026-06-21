from app.repositories.dashboard_repository import (
    DashboardRepository
)

from app.repositories.intelligence_query_repository import (
    IntelligenceQueryRepository
)

from app.services.alert_engine import (
    AlertEngine
)


class OverviewService:

    @staticmethod
    def get_overview(
        db
    ):

        dashboard = (

            DashboardRepository
            .get_dashboard_summary(
                db
            )

        )

        congestion_summary = (

            DashboardRepository
            .get_congestion_summary(
                db
            )

        )

        resource_demand = (

            DashboardRepository
            .get_resource_demand(
                db
            )

        )

        top_hotspots = (

            DashboardRepository
            .get_hotspots(
                db,
                limit=5
            )

        )

        police_workload = (

            DashboardRepository
            .get_police_workload(
                db,
                limit=5
            )

        )

        top_risk_zones = (

            DashboardRepository
            .get_risk_zones(
                db
            )[:5]

        )

        attention_required = (

            IntelligenceQueryRepository
            .get_attention_required(
                db
            )[:5]

        )

        alerts = (

            AlertEngine
            .generate_alerts(

                dashboard,

                resource_demand,

                top_hotspots,

                attention_required

            )

        )

        return {

            "dashboard":
            dashboard,

            "congestion_summary":
            congestion_summary,

            "resource_demand":
            resource_demand,

            "top_hotspots":
            top_hotspots,

            "police_workload":
            police_workload,

            "top_risk_zones":
            top_risk_zones,

            "attention_required":
            attention_required,

            "alerts":
            alerts

        }