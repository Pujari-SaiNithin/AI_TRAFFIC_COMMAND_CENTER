import pandas as pd

print("=" * 60)
print("CLOSURE MODEL PREPARATION")
print("=" * 60)

df = pd.read_csv("../outputs/risk_dataset.csv")

print("\nOriginal Shape")
print(df.shape)

# ----------------------------------
# Feature Selection
# ----------------------------------

features = [

    "event_cause",

    "priority",

    "event_type",

    "station_frequency",

    "zone_frequency",

    "junction_frequency",

    "closure_frequency",

    "event_density",

    "risk_score"

]

target = "requires_road_closure"

model_df = df[features + [target]].copy()

# ----------------------------------
# Fill Missing
# ----------------------------------

model_df["zone_frequency"] = (
    model_df["zone_frequency"]
    .fillna(0)
)

model_df["junction_frequency"] = (
    model_df["junction_frequency"]
    .fillna(0)
)

# ----------------------------------
# One Hot Encoding
# ----------------------------------

model_df = pd.get_dummies(
    model_df,
    columns=[
        "event_cause",
        "priority",
        "event_type"
    ]
)

print("\nPrepared Dataset Shape")
print(model_df.shape)

print("\nColumns")

print(model_df.columns.tolist())

# ----------------------------------
# Save
# ----------------------------------

model_df.to_csv(
    "../outputs/closure_model_dataset.csv",
    index=False
)

print("\nDataset Saved")