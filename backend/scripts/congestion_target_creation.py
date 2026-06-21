import pandas as pd
import numpy as np

print("=" * 60)
print("CONGESTION TARGET CREATION")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/impact_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# =====================================================
# CONGESTION SCORE
# =====================================================

df["congestion_score"] = (

    0.40 * df["impact_score"]

    +

    0.30 * df["risk_score"]

    +

    0.30 * df["closure_probability"]

)

df["congestion_score"] = (

    df["congestion_score"]
    .round(2)

)

print("\nCongestion Score Created")

# =====================================================
# CONGESTION LEVELS
# =====================================================

conditions = [

    df["congestion_score"] >= 60,

    df["congestion_score"] >= 45,

    df["congestion_score"] >= 25

]

choices = [

    "Severe",

    "High",

    "Medium"

]

df["congestion_level"] = np.select(

    conditions,
    choices,
    default="Low"

)

print("\nCongestion Levels Created")

# =====================================================
# PREVIEW
# =====================================================

print("\nCONGESTION PREVIEW")

print(

    df[
        [
            "event_cause",
            "risk_score",
            "closure_probability",
            "impact_score",
            "congestion_score",
            "congestion_level"
        ]
    ]
    .head(20)

)

# =====================================================
# DISTRIBUTION
# =====================================================

print("\nCONGESTION DISTRIBUTION")

print(

    df["congestion_level"]
    .value_counts()

)

# =====================================================
# STATS
# =====================================================

print("\nCONGESTION SCORE STATS")

print(

    df["congestion_score"]
    .describe()

)

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "../outputs/congestion_dataset.csv",
    index=False
)

print("\nDataset Saved")

print(
    "\nOutput File: outputs/congestion_dataset.csv"
)