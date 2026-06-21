import pandas as pd

print("=" * 60)
print("HEATMAP INTELLIGENCE")
print("=" * 60)

df = pd.read_csv("../outputs/risk_dataset.csv")

print("\nDataset Loaded")
print(df.shape)

# ---------------------------------
# Heatmap Dataset
# ---------------------------------

heatmap_df = df[
    [
        "latitude",
        "longitude",
        "event_cause",
        "risk_score",
        "risk_category",
        "police_station",
        "zone",
        "junction"
    ]
].copy()

print("\nHEATMAP PREVIEW")

print(
    heatmap_df.head(20)
)

# ---------------------------------
# Top Risk Locations
# ---------------------------------

top_risk_locations = (
    heatmap_df
    .sort_values(
        by="risk_score",
        ascending=False
    )
)

print("\nTOP RISK LOCATIONS")

print(
    top_risk_locations.head(20)
)

# ---------------------------------
# Save Dataset
# ---------------------------------

heatmap_df.to_csv(
    "../outputs/heatmap_dataset.csv",
    index=False
)

print("\nHeatmap Dataset Saved Successfully")