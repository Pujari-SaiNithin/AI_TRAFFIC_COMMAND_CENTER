import pandas as pd


class TemporalIntelligenceService:

    @staticmethod
    def get_temporal_intelligence():

        df = pd.read_csv(
            r"D:\AI_Traffic_Command_Center\outputs\feature_dataset.csv"
        )

        hourly = (

            df.groupby(
                "event_hour"
            )

            .size()

            .reset_index(
                name="event_count"
            )

            .sort_values(
                "event_count",
                ascending=False
            )

            .head(10)

        )

        weekday = (

            df.groupby(
                "event_weekday"
            )

            .size()

            .reset_index(
                name="event_count"
            )

            .sort_values(
                "event_count",
                ascending=False
            )

        )

        monthly = (

            df.groupby(
                "event_month"
            )

            .size()

            .reset_index(
                name="event_count"
            )

            .sort_values(
                "event_count",
                ascending=False
            )

        )

        weekend = {

            "weekend_events":
            int(
                len(
                    df[
                        df["is_weekend"] == 1
                    ]
                )
            ),

            "weekday_events":
            int(
                len(
                    df[
                        df["is_weekend"] == 0
                    ]
                )
            )

        }

        return {

            "peak_hours":
            hourly.to_dict(
                orient="records"
            ),

            "weekday_distribution":
            weekday.to_dict(
                orient="records"
            ),

            "monthly_distribution":
            monthly.to_dict(
                orient="records"
            ),

            "weekend_analysis":
            weekend

        }