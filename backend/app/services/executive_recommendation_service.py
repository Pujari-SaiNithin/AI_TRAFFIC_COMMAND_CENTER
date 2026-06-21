class ExecutiveRecommendationService:

    @staticmethod
    def generate(

        alerts,
        resource_demand,
        hotspots,
        attention_required

    ):

        # ----------------------------------
        # RESOURCE CRISIS
        # ----------------------------------

        for resource in resource_demand:

            if (

                resource["priority"]

                ==

                "CRITICAL"

            ):

                return {

                    "urgency":
                    "CRITICAL",

                    "priority_action":

                    f'Deploy additional {resource["resource"]}',

                    "reason":

                    f'{resource["resource"]} demand exceeds operational threshold',

                    "target_zone":

                    hotspots[0]["zone"]
                    if hotspots
                    else
                    "City Wide",

                    "expected_impact":

                    "Reduce congestion and improve incident clearance"

                }

        # ----------------------------------
        # HOTSPOT ACTION
        # ----------------------------------

        if hotspots:

            top_hotspot = hotspots[0]

            if top_hotspot["risk_index"] >= 100:

                return {

                    "urgency":
                    "HIGH",

                    "priority_action":
                    "Increase field patrol deployment",

                    "reason":

                    f'{top_hotspot["police_station"]} hotspot exceeds risk threshold',

                    "target_zone":
                    top_hotspot["zone"],

                    "expected_impact":

                    "Reduce incident escalation probability"

                }

        # ----------------------------------
        # ATTENTION REQUIRED
        # ----------------------------------

        if attention_required:

            incident = attention_required[0]

            return {

                "urgency":
                "HIGH",

                "priority_action":
                "Dispatch rapid response team",

                "reason":

                f'Incident {incident["incident_id"]} requires operational attention',

                "target_zone":
                incident["zone"],

                "expected_impact":

                "Reduce response delay"

            }

        # ----------------------------------
        # NORMAL OPERATIONS
        # ----------------------------------

        return {

            "urgency":
            "LOW",

            "priority_action":
            "Continue standard monitoring",

            "reason":
            "No critical operational issues detected",

            "target_zone":
            "City Wide",

            "expected_impact":
            "Maintain traffic flow"

        }