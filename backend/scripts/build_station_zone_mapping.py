import pandas as pd

df = pd.read_csv(
    "../dataset/astram_events.csv"
)

mapping = (

    df[
        df["zone"].notna()
    ]

    .groupby(
        "police_station"
    )["zone"]

    .agg(
        lambda x: x.mode().iloc[0]
    )

    .reset_index()

)

print(mapping.head(20))

print("\nTotal Mappings:")
print(len(mapping))

mapping.to_csv(
    "../outputs/station_zone_mapping.csv",
    index=False
)

print(
    "\nSaved station_zone_mapping.csv"
)