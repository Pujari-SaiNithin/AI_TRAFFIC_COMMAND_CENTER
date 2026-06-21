from app.models.location_statistics import (
    LocationStatistics
)


class LocationStatisticsRepository:

    @staticmethod
    def get_location_stats(
        db,
        zone,
        junction
    ):

        return (

            db.query(
                LocationStatistics
            )

            .filter(
                LocationStatistics.zone == zone
            )

            .filter(
                LocationStatistics.junction == junction
            )

            .first()

        )