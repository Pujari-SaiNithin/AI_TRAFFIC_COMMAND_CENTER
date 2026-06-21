import pandas as pd

print("=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# Load dataset
df = pd.read_csv("../dataset/astram_events.csv")

# Datetime conversion
df["start_datetime"] = pd.to_datetime(
    df["start_datetime"],
    format="mixed",
    errors="coerce"
)

print("\nDataset Loaded")
print(df.shape)

# Time Features

df["event_hour"] = df["start_datetime"].dt.hour

df["event_day"] = df["start_datetime"].dt.day

df["event_month"] = df["start_datetime"].dt.month

df["event_year"] = df["start_datetime"].dt.year

df["event_weekday"] = df["start_datetime"].dt.day_name()

df["is_weekend"] = (
    df["start_datetime"].dt.weekday >= 5
).astype(int)

print("\nTime Features Created")

# Station Frequency

df["station_frequency"] = (
    df.groupby("police_station")["police_station"]
      .transform("count")
)

# Fill before frequency calculation

df["zone"] = df["zone"].fillna("Unknown_Zone")
df["junction"] = df["junction"].fillna("Unknown_Junction")

# Zone Frequency

df["zone_frequency"] = (
    df.groupby("zone")["zone"]
      .transform("count")
)

# Junction Frequency

df["junction_frequency"] = (
    df.groupby("junction")["junction"]
      .transform("count")
)

print("\nFrequency Features Created")


print("\nFeature Preview")

print(
    df[
        [
            "police_station",
            "station_frequency",
            "zone",
            "zone_frequency",
            "junction",
            "junction_frequency"
        ]
    ].head()
)

# Closure Frequency

closure_frequency = (
    df.groupby("event_cause")["requires_road_closure"]
      .mean()
)

df["closure_frequency"] = (
    df["event_cause"]
      .map(closure_frequency)
)

# Event Density

event_density = (
    df["event_cause"]
      .value_counts()
)

df["event_density"] = (
    df["event_cause"]
      .map(event_density)
)

print("\nClosure & Density Features Created")


print("\nClosure Preview")

print(
    df[
        [
            "event_cause",
            "requires_road_closure",
            "closure_frequency",
            "event_density"
        ]
    ].head(10)
)


# Priority Encoding

priority_map = {
    "Low": 0,
    "High": 1
}

df["priority_encoded"] = (
    df["priority"]
      .map(priority_map)
)

# Event Type Encoding

event_type_map = {
    "unplanned": 0,
    "planned": 1
}

df["event_type_encoded"] = (
    df["event_type"]
      .map(event_type_map)
)

print("\nEncoded Features Created")




print("\nEncoding Preview")

print(
    df[
        [
            "priority",
            "priority_encoded",
            "event_type",
            "event_type_encoded"
        ]
    ].head(10)
)



import os

os.makedirs("../outputs", exist_ok=True)

df.to_csv(
    "../outputs/feature_dataset.csv",
    index=False
)

print("\nFeature Dataset Saved")