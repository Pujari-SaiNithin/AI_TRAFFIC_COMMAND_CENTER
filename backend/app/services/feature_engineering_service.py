from datetime import datetime

from app.repositories.location_statistics_repository import (
    LocationStatisticsRepository
)


class FeatureEngineeringService:

    @staticmethod
    def create_features(
        incident,
        db
    ):

        now = datetime.utcnow()

        # -----------------------------------
        # HISTORICAL LOCATION INTELLIGENCE
        # -----------------------------------

        location_stats = (

            LocationStatisticsRepository
            .get_location_stats(

                db,

                incident.zone,

                incident.junction

            )

        )

        # -----------------------------------
        # HISTORICAL FEATURES
        # -----------------------------------

        if location_stats:

            station_frequency = int(
                location_stats.historical_incidents
            )

            zone_frequency = int(
                location_stats.historical_incidents
            )

            junction_frequency = int(
                location_stats.historical_incidents
            )

            event_density = float(
                location_stats.risk_index
            )

        else:

            station_frequency = 1

            zone_frequency = 1

            junction_frequency = 1

            event_density = 1

        # -----------------------------------
        # CLUSTER ID
        # FUTURE HOTSPOT CLUSTERING
        # -----------------------------------

        cluster_id = 0

        # -----------------------------------
        # FEATURES
        # -----------------------------------

        features = {

            "station_frequency":
            station_frequency,

            "zone_frequency":
            zone_frequency,

            "junction_frequency":
            junction_frequency,

            "event_density":
            event_density,

            "cluster_id":
            cluster_id,

            "event_cause":
            incident.event_cause,

            "priority":
            incident.priority,

            "event_type":
            incident.event_type,

            "event_hour":
            now.hour,

            "event_month":
            now.month,

            "is_weekend":
            int(
                now.weekday() >= 5
            )
        }

        return features