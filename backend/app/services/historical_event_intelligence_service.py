import pandas as pd


class HistoricalEventIntelligenceService:

    @staticmethod
    def get_historical_event_intelligence():

        df = pd.read_csv(
            r"D:\AI_Traffic_Command_Center\outputs\enriched_zone_dataset.csv"
        )

        total_events = len(df)

        planned_events = len(
            df[
                df["event_type"] == "planned"
            ]
        )

        unplanned_events = len(
            df[
                df["event_type"] == "unplanned"
            ]
        )

        planned_percentage = round(
            (planned_events / total_events) * 100,
            2
        )

        unplanned_percentage = round(
            (unplanned_events / total_events) * 100,
            2
        )

        top_event_causes = (

            df["event_cause"]

            .fillna("unknown")

            .value_counts()

            .head(10)

            .reset_index()

        )

        top_event_causes.columns = [
            "event_cause",
            "count"
        ]

        top_zones = (

            df["zone"]

            .fillna("UNMAPPED")

            .value_counts()

            .head(10)

            .reset_index()

        )

        top_zones.columns = [
            "zone",
            "count"
        ]

        top_stations = (

            df["police_station"]

            .value_counts()

            .head(10)

            .reset_index()

        )

        top_stations.columns = [
            "police_station",
            "count"
        ]

        return {

            "total_events":
            total_events,

            "planned_events":
            planned_events,

            "unplanned_events":
            unplanned_events,

            "planned_percentage":
            planned_percentage,

            "unplanned_percentage":
            unplanned_percentage,

            "top_event_causes":
            top_event_causes.to_dict(
                orient="records"
            ),

            "top_zones":
            top_zones.to_dict(
                orient="records"
            ),

            "top_police_stations":
            top_stations.to_dict(
                orient="records"
            )

        }