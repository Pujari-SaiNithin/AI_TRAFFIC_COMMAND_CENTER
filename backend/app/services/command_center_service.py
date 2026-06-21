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

from app.services.traffic_operations_kpi_service import (
    TrafficOperationsKPIService
)

from app.services.executive_recommendation_service import (
    ExecutiveRecommendationService
)


class CommandCenterService:

    @staticmethod
    def get_command_center(
        db
    ):

        dashboard = (

            DashboardRepository
            .get_dashboard_summary(
                db
            )

        )

        dispatch_performance = (

            DispatchPerformanceService
            .get_performance_metrics(
                db
            )

        )

        kpis = (
            TrafficOperationsKPIService
            .get_kpis(
                db
            )
        )

        hotspots = (

            DashboardRepository
            .get_hotspots(
                db,
                limit=5
            )

        )

        risk_zones = (

            DashboardRepository
            .get_risk_zones(
                db
            )[:5]

        )

        police_workload = (

            DashboardRepository
            .get_police_workload(
                db,
                limit=5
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
            )[:5]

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
        
        executive_recommendation = (
            ExecutiveRecommendationService
            
            .generate(
                
                alerts,
                resource_demand,
                hotspots,
                attention_required
            )
        )

        critical_alerts = len(

            [

                alert

                for alert in alerts

                if alert["severity"] == "CRITICAL"

            ]

        )

        city_status = "STABLE"

        if critical_alerts >= 3:

            city_status = "CRITICAL"

        elif critical_alerts >= 1:

            city_status = "ELEVATED"

        return {

            "city_status":
            city_status,

            "kpis":
            kpis,

            "executive_recommendation":
            executive_recommendation,



            "dashboard":
            dashboard,

            "dispatch_performance":
            dispatch_performance,

            "resource_demand":
            resource_demand,

            "top_hotspots":
            hotspots,

            "top_risk_zones":
            risk_zones,

            "police_workload":
            police_workload,

            "attention_required":
            attention_required,

            "alerts":
            alerts

        }