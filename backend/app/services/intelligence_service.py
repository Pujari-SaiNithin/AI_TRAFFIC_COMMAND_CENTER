from datetime import datetime

from app.services.model_loader import ModelLoader


class IntelligenceService:

    @staticmethod
    def calculate_priority(
        impact_score,
        closure_probability,
        escalation_probability,
        slow_resolution_probability
    ):

        if (
            impact_score >= 75
            or escalation_probability >= 80
        ):
            return "EMERGENCY"

        if (
            impact_score >= 60
            or closure_probability >= 70
        ):
            return "URGENT"

        if (
            escalation_probability >= 50
            or slow_resolution_probability >= 50
        ):
            return "DISPATCH"

        return "MONITOR"

    @staticmethod
    def resource_recommendation(
        priority
    ):

        mapping = {

            "EMERGENCY":
            "Rapid Response Team + Traffic Police + Crane",

            "URGENT":
            "Traffic Police + Recovery Vehicle",

            "DISPATCH":
            "Traffic Patrol Unit",

            "MONITOR":
            "Remote Monitoring"
        }

        return mapping.get(
            priority,
            "Remote Monitoring"
        )

    @staticmethod
    def estimate_resolution_time(
        priority
    ):

        mapping = {

            "EMERGENCY": 30,
            "URGENT": 60,
            "DISPATCH": 120,
            "MONITOR": 180
        }

        return mapping.get(
            priority,
            180
        )

    @staticmethod
    def generate_intelligence(
        incident_data
    ):

        priority = (
            IntelligenceService.calculate_priority(
                incident_data["impact_score"],
                incident_data["closure_probability"],
                incident_data["escalation_probability"],
                incident_data["slow_resolution_probability"]
            )
        )

        return {

            "risk_score":
            incident_data["risk_score"],

            "risk_category":
            incident_data["risk_category"],

            "closure_probability":
            incident_data["closure_probability"],

            "impact_score":
            incident_data["impact_score"],

            "impact_category":
            incident_data["impact_category"],

            "congestion_score":
            incident_data["congestion_score"],

            "congestion_level":
            incident_data["congestion_level"],

            "escalation_probability":
            incident_data["escalation_probability"],

            "escalation_risk":
            incident_data["escalation_risk"],

            "slow_resolution_probability":
            incident_data["slow_resolution_probability"],

            "operational_priority":
            priority,

            "resource_recommendation":
            IntelligenceService.resource_recommendation(
                priority
            ),

            "estimated_resolution_minutes":
            IntelligenceService.estimate_resolution_time(
                priority
            ),

            "intelligence_generated_at":
            datetime.utcnow()
        }