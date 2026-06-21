import pandas as pd
import numpy as np

from sqlalchemy import create_engine


# ----------------------------------------
# DATABASE
# ----------------------------------------

DATABASE_URL = (
    "postgresql://postgres:Nithinsai_2005"
    "@localhost:5432/traffic_command_center"
)

engine = create_engine(
    DATABASE_URL
)


# ----------------------------------------
# LOAD DATASET
# ----------------------------------------

df = pd.read_csv(
    r"D:\AI_Traffic_Command_Center\outputs\enriched_zone_dataset.csv"
)

print(
    f"\nDataset Shape: {df.shape}"
)


# ----------------------------------------
# CLEANING
# ----------------------------------------

df["zone"] = (
    df["zone"]
    .fillna("UNMAPPED")
    .astype(str)
)

df["junction"] = (
    df["junction"]
    .fillna("UNMAPPED")
    .astype(str)
)

df["police_station"] = (
    df["police_station"]
    .fillna("Unknown_Station")
    .astype(str)
)

df["event_cause"] = (
    df["event_cause"]
    .fillna("unknown")
    .astype(str)
)

df["requires_road_closure"] = (
    df["requires_road_closure"]
    .fillna(False)
)


# ----------------------------------------
# GROUPING
# ----------------------------------------

records = []

grouped = df.groupby(
    [
        "zone",
        "junction",
        "police_station"
    ]
)

for (
    zone,
    junction,
    police_station
), group in grouped:

    total_incidents = len(group)

    accidents = len(

        group[
            group[
                "event_cause"
            ]
            .str.contains(
                "accident",
                case=False,
                na=False
            )
        ]

    )

    breakdowns = len(

        group[
            group[
                "event_cause"
            ]
            .str.contains(
                "breakdown",
                case=False,
                na=False
            )
        ]

    )

    construction = len(

        group[
            group[
                "event_cause"
            ]
            .str.contains(
                "construction",
                case=False,
                na=False
            )
        ]

    )

    road_closure_events = int(

        group[
            "requires_road_closure"
        ]
        .sum()

    )

    risk_index = (

        total_incidents * 0.40 +

        accidents * 0.25 +

        breakdowns * 0.15 +

        construction * 0.10 +

        road_closure_events * 0.10

    )

    records.append({

        "zone":
        zone,

        "junction":
        junction,

        "police_station":
        police_station,

        "historical_incidents":
        total_incidents,

        "historical_accidents":
        accidents,

        "historical_breakdowns":
        breakdowns,

        "historical_construction":
        construction,

        "road_closure_events":
        road_closure_events,

        "risk_index":
        round(
            risk_index,
            2
        )

    })


# ----------------------------------------
# SAVE
# ----------------------------------------

stats_df = pd.DataFrame(
    records
)

print(
    f"\nStatistics Rows: {len(stats_df)}"
)

stats_df.to_sql(

    "location_statistics",

    engine,

    if_exists="replace",

    index=False

)

print(
    "\nLocation Statistics Built Successfully"
)