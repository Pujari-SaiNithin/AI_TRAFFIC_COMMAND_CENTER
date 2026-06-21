import pandas as pd

print("=" * 60)
print("EVENT INTELLIGENCE")
print("=" * 60)

df = pd.read_csv("../outputs/clean_feature_dataset.csv")

# -----------------------------
# Top Police Stations
# -----------------------------

top_stations = (
    df["police_station"]
    .value_counts()
    .head(10)
)

print("\nTOP 10 POLICE STATIONS")
print(top_stations)

# -----------------------------
# Top Zones
# -----------------------------

top_zones = (
    df["zone"]
    .value_counts()
    .head(10)
)

print("\nTOP ZONES")
print(top_zones)

# -----------------------------
# Top Junctions
# -----------------------------

top_junctions = (
    df["junction"]
    .value_counts()
    .head(10)
)

print("\nTOP JUNCTIONS")
print(top_junctions)

# -----------------------------
# Top Event Causes
# -----------------------------

top_causes = (
    df["event_cause"]
    .value_counts()
    .head(10)
)

print("\nTOP EVENT CAUSES")
print(top_causes)


# ---------------------------------
# Station Workload Score
# ---------------------------------

station_workload = (
    df.groupby("police_station")
      .agg(
          incidents=("id", "count"),
          closures=("requires_road_closure", "sum"),
          high_priority=("priority_encoded", "sum")
      )
)

station_workload["workload_score"] = (
    station_workload["incidents"] * 0.5
    + station_workload["closures"] * 2
    + station_workload["high_priority"] * 1.5
)

station_workload = (
    station_workload
    .sort_values(
        by="workload_score",
        ascending=False
    )
)

print("\nTOP 10 WORKLOAD STATIONS")
print(
    station_workload.head(10)
)



# ---------------------------------
# Cause Intelligence
# ---------------------------------

cause_intelligence = (
    df.groupby("event_cause")
      .agg(
          incidents=("id", "count"),
          closures=("requires_road_closure", "sum"),
          high_priority=("priority_encoded", "sum")
      )
)

cause_intelligence["closure_rate"] = (
    cause_intelligence["closures"]
    / cause_intelligence["incidents"]
)

cause_intelligence = (
    cause_intelligence
    .sort_values(
        by="closure_rate",
        ascending=False
    )
)

print("\nCAUSE INTELLIGENCE")
print(cause_intelligence)