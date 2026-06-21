class DecisionEngine:

    @staticmethod
    def calculate_operational_score(

        escalation_probability,
        slow_resolution_probability,
        congestion_level,
        historical_risk_index

    ):

        congestion_score = {

            "Low": 25,
            "Medium": 50,
            "High": 75,
            "Severe": 100

        }.get(
            congestion_level,
            25
        )

        historical_score = (

            min(
                historical_risk_index,
                117.8
            )

            / 117.8

        ) * 100

        score = (

            escalation_probability * 0.30 +

            slow_resolution_probability * 0.20 +

            congestion_score * 0.15 +

            historical_score * 0.35

        )

        return round(score, 2)

    @staticmethod
    def determine_priority(
        score
    ):

        if score >= 70:
            return "EMERGENCY"

        if score >= 50:
            return "URGENT"

        if score >= 30:
            return "DISPATCH"

        return "MONITOR"

    @staticmethod
    def determine_risk_category(
        score
    ):

        if score >= 70:
            return "CRITICAL"

        if score >= 50:
            return "HIGH"

        if score >= 30:
            return "MEDIUM"

        return "LOW"