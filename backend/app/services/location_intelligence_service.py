import pandas as pd

from app.models.location_statistics import (
    LocationStatistics
)


class LocationIntelligenceService:

    @staticmethod
    def get_hotspot_locations(db):

        hotspots = (

            db.query(
                LocationStatistics
            )

            .order_by(
                LocationStatistics.risk_index.desc()
            )

            .limit(20)

            .all()

        )

        df = pd.read_csv(
            r"D:\AI_Traffic_Command_Center\outputs\feature_dataset.csv"
        )

        results = []

        for hotspot in hotspots:

            zone_rows = df[

                df["zone"]
                .astype(str)
                .str.strip()

                ==

                hotspot.zone

            ]

            if len(zone_rows) == 0:
                continue

            row = zone_rows.iloc[0]

            results.append({

                "zone":
                hotspot.zone,

                "police_station":
                hotspot.police_station,

                "risk_index":
                hotspot.risk_index,

                "latitude":
                float(
                    row["latitude"]
                ),

                "longitude":
                float(
                    row["longitude"]
                )

            })

        return results