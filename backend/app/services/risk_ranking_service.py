class RiskRankingService:

    CONGESTION_WEIGHTS = {

        "Low": 25,
        "Medium": 50,
        "High": 75,
        "Severe": 100
    }

    PRIORITY_WEIGHTS = {

        "MONITOR": 25,
        "DISPATCH": 50,
        "URGENT": 75,
        "EMERGENCY": 100
    }

    @staticmethod
    def calculate_risk_score(

        escalation_probability,
        slow_resolution_probability,
        congestion_level,
        operational_priority

    ):

        congestion_weight = (

            RiskRankingService
            .CONGESTION_WEIGHTS
            .get(
                congestion_level,
                25
            )

        )

        priority_weight = (

            RiskRankingService
            .PRIORITY_WEIGHTS
            .get(
                operational_priority,
                25
            )

        )

        score = (

            escalation_probability * 0.40 +

            slow_resolution_probability * 0.30 +

            congestion_weight * 0.20 +

            priority_weight * 0.10

        )

        return round(score, 2)

    @staticmethod
    def determine_risk_level(
        score
    ):

        if score >= 91:
            return "CRITICAL"

        if score >= 76:
            return "HIGH"

        if score >= 51:
            return "MEDIUM"

        return "LOW"