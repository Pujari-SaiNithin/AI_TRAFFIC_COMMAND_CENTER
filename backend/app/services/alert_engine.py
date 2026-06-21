class AlertEngine:

    @staticmethod
    def generate_alerts(

        dashboard,
        resource_demand,
        hotspots,
        attention_required

    ):

        alerts = []

        # -------------------------
        # RESOURCE ALERTS
        # -------------------------

        for resource in resource_demand:

            if (

                resource["resource"]
                ==
                "Tow Vehicles"

                and

                resource["estimated_demand"]
                >= 4000

            ):

                alerts.append({

                    "alert_type":
                    "RESOURCE",

                    "severity":
                    "CRITICAL",

                    "message":
                    "Tow vehicle demand exceeds city threshold"

                })

        # -------------------------
        # HOTSPOT ALERTS
        # -------------------------

        for hotspot in hotspots:

            if hotspot["risk_index"] >= 100:

                alerts.append({

                    "alert_type":
                    "HOTSPOT",

                    "severity":
                    "CRITICAL",

                    "message":

                    f'{hotspot["police_station"]} hotspot risk exceeds 100'

                })

        # -------------------------
        # LIVE INCIDENT ALERTS
        # -------------------------

        for incident in attention_required:

            if (

                incident["operational_priority"]
                in
                [
                    "URGENT",
                    "EMERGENCY"
                ]

            ):

                alerts.append({

                    "alert_type":
                    "LIVE_INCIDENT",

                    "severity":
                    "HIGH",

                    "message":

                    f'Incident {incident["incident_id"]} requires immediate response'

                })

        # -------------------------
        # DISPATCH ALERT
        # -------------------------

        if (

            dashboard[
                "dispatch_incidents"
            ]

            >= 5

        ):

            alerts.append({

                "alert_type":
                "OPERATIONS",

                "severity":
                "HIGH",

                "message":
                "Multiple dispatch incidents active"

            })

        return alerts