import pandas as pd

print("=" * 60)
print("RESOLUTION TARGET ANALYSIS")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/impact_dataset.csv"
)

# =====================================================
# KEEP ONLY CLOSED EVENTS
# =====================================================

df = df[
    df["closed_datetime"].notna()
].copy()

print("\nUsable Records")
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
# REMOVE INVALID DATETIMES
# =====================================================

df = df[
    df["start_datetime"].notna()
]

df = df[
    df["closed_datetime"].notna()
]

# =====================================================
# RESOLUTION TIME
# =====================================================

df["resolution_minutes"] = (

    df["closed_datetime"]
    -
    df["start_datetime"]

).dt.total_seconds() / 60

# =====================================================
# NEGATIVE DURATIONS
# =====================================================

negative_count = (

    df["resolution_minutes"] < 0

).sum()

print("\nNegative Durations")
print(negative_count)

# =====================================================
# REMOVE NEGATIVE VALUES
# =====================================================

df = df[
    df["resolution_minutes"] >= 0
]

# =====================================================
# STATISTICS
# =====================================================

print("\nResolution Statistics")

print(
    df["resolution_minutes"]
    .describe()
)

# =====================================================
# PERCENTILES
# =====================================================

print("\nResolution Percentiles")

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

# =====================================================
# LONGEST EVENTS
# =====================================================

print("\nTop 20 Longest Resolutions")

print(

    df[
        [
            "event_cause",
            "priority",
            "resolution_minutes"
        ]
    ]

    .sort_values(
        by="resolution_minutes",
        ascending=False
    )

    .head(20)

)

# =====================================================
# EVENT CAUSE ANALYSIS
# =====================================================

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
# PRIORITY ANALYSIS
# =====================================================

print("\nAVERAGE RESOLUTION BY PRIORITY")

print(

    df.groupby(
        "priority"
    )["resolution_minutes"]

    .mean()

    .sort_values(
        ascending=False
    )

)

# =====================================================
# SAVE CLEAN DATA
# =====================================================

df.to_csv(
    "../outputs/resolution_analysis_dataset.csv",
    index=False
)

print("\nAnalysis Dataset Saved")

print(
    "\nOutput File: outputs/resolution_analysis_dataset.csv"
)