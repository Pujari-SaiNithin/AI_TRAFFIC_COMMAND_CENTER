from app.repositories.dashboard_repository import (
    DashboardRepository
)

from app.repositories.intelligence_query_repository import (
    IntelligenceQueryRepository
)

from app.services.dispatch_performance_service import (
    DispatchPerformanceService
)

from app.services.alert_engine import (
    AlertEngine
)


class TrafficOperationsKPIService:

    @staticmethod
    def get_kpis(
        db
    ):

        dashboard = (
            DashboardRepository
            .get_dashboard_summary(
                db
            )
        )

        hotspots = (
            DashboardRepository
            .get_hotspots(
                db,
                limit=20
            )
        )

        resource_demand = (
            DashboardRepository
            .get_resource_demand(
                db
            )
        )

        attention_required = (
            IntelligenceQueryRepository
            .get_attention_required(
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

        dispatch_metrics = (
            DispatchPerformanceService
            .get_performance_metrics(
                db
            )
        )

        critical_hotspots = len(
            [
                h
                for h in hotspots
                if h["risk_index"] >= 100
            ]
        )

        critical_alerts = len(
            [
                a
                for a in alerts
                if a["severity"] == "CRITICAL"
            ]
        )

        active_incidents = (
            dashboard["dispatch_incidents"]
            +
            dashboard["monitor_incidents"]
        )

        resolved_incidents = (

            dashboard["quick_resolution"]
            +
            dashboard["moderate_resolution"]
            +
            dashboard["delayed_resolution"]
            +
            dashboard["extended_resolution"]

        )

        city_health_score = 100

        city_health_score -= (
            critical_alerts * 10
        )

        city_health_score -= (
            critical_hotspots * 5
        )

        city_health_score = max(
            city_health_score,
            0
        )

        dispatch_efficiency = max(

            100
            -
            critical_alerts * 3,

            0

        )

        return {

            "city_health_score":
            city_health_score,

            "active_incidents":
            active_incidents,

            "resolved_incidents":
            resolved_incidents,

            "critical_hotspots":
            critical_hotspots,

            "critical_alerts":
            critical_alerts,

            "dispatch_efficiency":
            dispatch_efficiency,

            "average_resolution_time_minutes":

            dispatch_metrics[
                "average_resolution_time_minutes"
            ]

        }