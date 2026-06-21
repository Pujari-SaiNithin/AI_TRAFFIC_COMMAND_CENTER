class ResourceRecommendationEngine:

    @staticmethod
    def recommend(
        incident
    ):

        cause = (
            incident.event_cause.lower()
        )

        if cause == "accident":

            return {
                "resource":
                "Traffic Police + Ambulance + Crane",

                "resolution_minutes":
                45
            }

        if cause == "vehicle_breakdown":

            return {
                "resource":
                "Traffic Police + Tow Vehicle",

                "resolution_minutes":
                30
            }

        if cause == "tree_fall":

            return {
                "resource":
                "Traffic Police + Municipal Tree Team",

                "resolution_minutes":
                90
            }

        if cause == "water_logging":

            return {
                "resource":
                "Traffic Police + Drainage Team",

                "resolution_minutes":
                120
            }

        if cause == "vip_movement":

            return {
                "resource":
                "Traffic Diversion Team",

                "resolution_minutes":
                20
            }

        return {

            "resource":
            "Traffic Police Team",

            "resolution_minutes":
            60
        }