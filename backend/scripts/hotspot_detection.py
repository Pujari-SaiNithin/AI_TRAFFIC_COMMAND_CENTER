import pandas as pd
from sklearn.cluster import DBSCAN

print("=" * 60)
print("HOTSPOT DETECTION")
print("=" * 60)

# ---------------------------------
# Load Risk Dataset
# ---------------------------------

df = pd.read_csv("../outputs/risk_dataset.csv")

print("\nDataset Loaded")
print(df.shape)

# ---------------------------------
# Coordinates
# ---------------------------------

coords = df[
    [
        "latitude",
        "longitude"
    ]
]

# ---------------------------------
# DBSCAN Clustering
# ---------------------------------

dbscan = DBSCAN(
    eps=0.0015,
    min_samples=8
)

df["cluster_id"] = dbscan.fit_predict(coords)

print("\nClusters Created")

print(
    df["cluster_id"]
      .value_counts()
      .head(20)
)

# ---------------------------------
# Remove Noise
# ---------------------------------

hotspots = (
    df[df["cluster_id"] != -1]
    .copy()
)

print("\nHotspot Records")
print(hotspots.shape)

# ---------------------------------
# Cluster Summary
# ---------------------------------

cluster_summary = (
    hotspots
    .groupby("cluster_id")
    .agg(
        events=("id", "count"),
        avg_risk=("risk_score", "mean"),
        max_risk=("risk_score", "max"),
        center_lat=("latitude", "mean"),
        center_lon=("longitude", "mean")
    )
    .reset_index()
)

cluster_summary = (
    cluster_summary
    .sort_values(
        by="events",
        ascending=False
    )
)

print("\nTOP HOTSPOTS")

print(
    cluster_summary.head(20)
)



print("\nCLUSTER 1 POLICE STATIONS")

cluster_1 = df[df["cluster_id"] == 1]

print(
    cluster_1["police_station"]
    .value_counts()
    .head(20)
)

# ---------------------------------
# Save Outputs
# ---------------------------------

hotspots.to_csv(
    "../outputs/hotspot_events.csv",
    index=False
)

cluster_summary.to_csv(
    "../outputs/hotspot_summary.csv",
    index=False
)

print("\nFiles Saved")
print("outputs/hotspot_events.csv")
print("outputs/hotspot_summary.csv")