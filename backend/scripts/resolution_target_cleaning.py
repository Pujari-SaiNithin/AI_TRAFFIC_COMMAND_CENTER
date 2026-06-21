import pandas as pd
import numpy as np

print("=" * 60)
print("RESOLUTION TARGET CLEANING")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/impact_dataset.csv"
)

print("\nOriginal Dataset")
print(df.shape)

# =====================================================
# KEEP CLOSED EVENTS
# =====================================================

df = df[
    df["closed_datetime"].notna()
].copy()

print("\nClosed Events")
print(len(df))

# =====================================================
# DATETIME CONVERSION
# =====================================================

df["start_datetime"] = pd.to_datetime(
    df["start_datetime"],
    utc=True,
    errors="coerce"
)

df["closed_datetime"] = pd.to_datetime(
    df["closed_datetime"],
    utc=True,
    errors="coerce"
)

# =====================================================
# REMOVE BAD DATETIMES
# =====================================================

df = df[
    df["start_datetime"].notna()
]

df = df[
    df["closed_datetime"].notna()
]

# =====================================================
# CREATE TARGET
# =====================================================

df["resolution_minutes"] = (

    df["closed_datetime"]
    -
    df["start_datetime"]

).dt.total_seconds() / 60

print("\nResolution Target Created")

# =====================================================
# REMOVE NEGATIVE VALUES
# =====================================================

negative_count = (

    df["resolution_minutes"] < 0

).sum()

print("\nNegative Records Removed")
print(negative_count)

df = df[
    df["resolution_minutes"] >= 0
]

# =====================================================
# REMOVE EXTREME OUTLIERS
# =====================================================

MAX_OPERATIONAL_MINUTES = 1440

outlier_count = (

    df["resolution_minutes"]
    > MAX_OPERATIONAL_MINUTES

).sum()

print("\nExtreme Outliers Removed")
print(outlier_count)

df = df[
    df["resolution_minutes"]
    <= MAX_OPERATIONAL_MINUTES
]

# =====================================================
# CREATE RESOLUTION CATEGORIES
# =====================================================

conditions = [

    df["resolution_minutes"] <= 30,

    df["resolution_minutes"] <= 120,

    df["resolution_minutes"] <= 480

]

choices = [

    "Quick",

    "Moderate",

    "Delayed"

]

df["resolution_category"] = np.select(

    conditions,
    choices,
    default="Extended"

)

# =====================================================
# FINAL STATS
# =====================================================

print("\nFINAL RECORDS")
print(len(df))

print("\nRESOLUTION STATISTICS")

print(
    df["resolution_minutes"]
    .describe()
)

print("\nRESOLUTION PERCENTILES")

print(
    df["resolution_minutes"]
    .quantile(
        [
            0.25,
            0.50,
            0.75,
            0.90,
            0.95,
            0.99
        ]
    )
)

print("\nRESOLUTION CATEGORY DISTRIBUTION")

print(
    df["resolution_category"]
    .value_counts()
)

print("\nAVERAGE RESOLUTION BY EVENT CAUSE")

print(
    df.groupby(
        "event_cause"
    )["resolution_minutes"]

    .mean()

    .sort_values(
        ascending=False
    )
)

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "../outputs/resolution_dataset.csv",
    index=False
)

print("\nClean Dataset Saved")

print(
    "\nOutput File: outputs/resolution_dataset.csv"
)