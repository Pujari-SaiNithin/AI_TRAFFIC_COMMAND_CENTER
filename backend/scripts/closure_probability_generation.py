import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("=" * 60)
print("CLOSURE PROBABILITY GENERATION")
print("=" * 60)

# ==================================================
# LOAD DATASET
# ==================================================

df = pd.read_csv(
    "../outputs/closure_model_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# ==================================================
# REMOVE LEAKAGE FEATURE
# ==================================================

if "closure_frequency" in df.columns:

    df = df.drop(
        columns=["closure_frequency"]
    )

# ==================================================
# FEATURES USED IN V3
# ==================================================

drop_columns = [

    "requires_road_closure",

    "station_frequency",

    "zone_frequency",

    "junction_frequency",

    "event_density"

]

X = df.drop(
    columns=drop_columns
)

y = df["requires_road_closure"]

# ==================================================
# TRAIN FINAL MODEL
# ==================================================

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=15,
    min_samples_split=10,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(
    X,
    y
)

print("\nFinal Model Trained")

# ==================================================
# GENERATE PROBABILITIES
# ==================================================

probabilities = model.predict_proba(X)[:, 1]

# ==================================================
# LOAD RISK DATASET
# ==================================================

risk_df = pd.read_csv(
    "../outputs/risk_dataset.csv"
)

# ==================================================
# ADD PROBABILITY COLUMN
# ==================================================

risk_df["closure_probability"] = (
    probabilities * 100
).round(2)

# ==================================================
# PREVIEW
# ==================================================

print("\nPROBABILITY PREVIEW")

print(
    risk_df[
        [
            "event_cause",
            "risk_score",
            "closure_probability"
        ]
    ]
    .head(20)
)

# ==================================================
# PROBABILITY STATISTICS
# ==================================================

print("\nPROBABILITY STATISTICS")

print(
    risk_df["closure_probability"]
    .describe()
)

# ==================================================
# SAVE
# ==================================================

risk_df.to_csv(
    "../outputs/closure_probability_dataset.csv",
    index=False
)

print("\nDataset Saved")

print(
    "\nOutput File: outputs/closure_probability_dataset.csv"
)