import pandas as pd

print("=" * 60)
print("FILL MISSING ZONES")
print("=" * 60)

df = pd.read_csv(
    "../dataset/astram_events.csv"
)

mapping = pd.read_csv(
    "../outputs/station_zone_mapping.csv"
)

station_zone_map = dict(

    zip(
        mapping["police_station"],
        mapping["zone"]
    )

)

before_missing = (
    df["zone"]
    .isna()
    .sum()
)

print(
    f"\nMissing Zones Before: {before_missing}"
)

df["zone"] = df.apply(

    lambda row:

    station_zone_map.get(
        row["police_station"]
    )

    if pd.isna(row["zone"])

    else row["zone"],

    axis=1

)

after_missing = (
    df["zone"]
    .isna()
    .sum()
)

print(
    f"Missing Zones After: {after_missing}"
)

df.to_csv(
    "../outputs/enriched_zone_dataset.csv",
    index=False
)

print(
    "\nSaved: enriched_zone_dataset.csv"
)