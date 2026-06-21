import pandas as pd


class PlannedUnplannedIntelligenceService:

    @staticmethod
    def get_intelligence():

        df = pd.read_csv(
            r"D:\AI_Traffic_Command_Center\outputs\enriched_zone_dataset.csv"
        )

        planned = df[
            df["event_type"] == "planned"
        ]

        unplanned = df[
            df["event_type"] == "unplanned"
        ]

        planned_hotspots = (

            planned["zone"]

            .value_counts()

            .head(10)

            .reset_index()

        )

        planned_hotspots.columns = [
            "zone",
            "count"
        ]

        unplanned_hotspots = (

            unplanned["zone"]

            .value_counts()

            .head(10)

            .reset_index()

        )

        unplanned_hotspots.columns = [
            "zone",
            "count"
        ]

        planned_stations = (

            planned["police_station"]

            .value_counts()

            .head(10)

            .reset_index()

        )

        planned_stations.columns = [
            "police_station",
            "count"
        ]

        unplanned_stations = (

            unplanned["police_station"]

            .value_counts()

            .head(10)

            .reset_index()

        )

        unplanned_stations.columns = [
            "police_station",
            "count"
        ]

        return {

            "planned_hotspots":
            planned_hotspots.to_dict(
                orient="records"
            ),

            "unplanned_hotspots":
            unplanned_hotspots.to_dict(
                orient="records"
            ),

            "planned_police_stations":
            planned_stations.to_dict(
                orient="records"
            ),

            "unplanned_police_stations":
            unplanned_stations.to_dict(
                orient="records"
            )

        }