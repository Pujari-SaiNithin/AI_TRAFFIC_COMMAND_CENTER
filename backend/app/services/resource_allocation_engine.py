from app.models.location_statistics import (
    LocationStatistics
)


class ResourceAllocationEngine:

    @staticmethod
    def allocate(
        incident,
        db
    ):

        station = (

            db.query(
                LocationStatistics
            )

            .filter(
                LocationStatistics.zone
                ==
                incident.zone
            )

            .order_by(
                LocationStatistics.risk_index
            )

            .first()

        )

        if station:

            dispatch_station = (
                station.police_station
            )

            station_risk = (
                station.risk_index
            )

        else:

            dispatch_station = (
                "Central Control Room"
            )

            station_risk = 0

        # -------------------------
        # DISPATCH ETA
        # -------------------------

        if station_risk >= 80:

            dispatch_minutes = 15

        elif station_risk >= 40:

            dispatch_minutes = 10

        else:

            dispatch_minutes = 5

        return {

            "dispatch_station":
            dispatch_station,

            "station_risk":
            station_risk,

            "estimated_dispatch_minutes":
            dispatch_minutes

        }