import pandas as pd
import numpy as np

print("=" * 60)
print("DECISION INTELLIGENCE ENGINE")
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
# LOAD ADDITIONAL INTELLIGENCE
# =====================================================

escalation_df = pd.read_csv(
    "../outputs/escalation_dataset.csv"
)

resolution_df = pd.read_csv(
    "../outputs/resolution_delay_prediction_dataset.csv"
)

congestion_df = pd.read_csv(
    "../outputs/congestion_dataset.csv"
)

# =====================================================
# MERGE REQUIRED INTELLIGENCE
# =====================================================

df["escalation_probability"] = (
    escalation_df["escalation_probability"]
)

df["slow_resolution_probability"] = (
    resolution_df["slow_resolution_probability"]
)

df["congestion_level"] = (
    congestion_df["congestion_level"]
)

print("\nIntelligence Sources Merged")

# =====================================================
# OPERATIONAL PRIORITY
# =====================================================

def get_priority(row):

    impact = row["impact_score"]

    closure = row["closure_probability"]

    escalation = row["escalation_probability"]

    congestion = row["congestion_level"]

    delay = row["slow_resolution_probability"]

    if (
        impact >= 75
        or closure >= 80
        or escalation >= 80
    ):
        return "CRITICAL"

    elif (
        impact >= 60
        or congestion == "Severe"
        or delay >= 70
    ):
        return "HIGH"

    elif impact >= 40:
        return "MEDIUM"

    else:
        return "LOW"

df["operational_priority"] = (
    df.apply(
        get_priority,
        axis=1
    )
)

print("\nOperational Priorities Created")

# =====================================================
# RESOURCE RECOMMENDATION
# =====================================================

def recommend_resources(priority):

    if priority == "CRITICAL":

        return pd.Series([

            12,
            5,
            "YES",
            "ZONE_SUPERVISOR",
            "YES"

        ])

    elif priority == "HIGH":

        return pd.Series([

            8,
            3,
            "YES",
            "SHIFT_INCHARGE",
            "NO"

        ])

    elif priority == "MEDIUM":

        return pd.Series([

            4,
            2,
            "NO",
            "CONTROL_ROOM",
            "NO"

        ])

    else:

        return pd.Series([

            2,
            0,
            "NO",
            "NONE",
            "NO"

        ])

df[
    [
        "recommended_officers",
        "recommended_barricades",
        "diversion_required",
        "escalate_to",
        "public_alert_required"
    ]
] = df["operational_priority"].apply(
    recommend_resources
)

print("\nResource Recommendations Created")

# =====================================================
# ACTION MESSAGE
# =====================================================

def build_action(row):

    return (

        f"Deploy {row['recommended_officers']} officers | "
        f"{row['recommended_barricades']} barricades | "
        f"Diversion: {row['diversion_required']} | "
        f"Escalate: {row['escalate_to']}"

    )

df["recommended_action"] = (
    df.apply(
        build_action,
        axis=1
    )
)

# =====================================================
# PRIORITY DISTRIBUTION
# =====================================================

print("\nPRIORITY DISTRIBUTION")

print(
    df["operational_priority"]
    .value_counts()
)

# =====================================================
# TOP INCIDENTS
# =====================================================

print("\nTOP CRITICAL INCIDENTS")

print(

    df[
        df["operational_priority"]
        == "CRITICAL"
    ][
        [
            "event_cause",
            "impact_score",
            "closure_probability",
            "escalation_probability",
            "slow_resolution_probability",
            "operational_priority"
        ]
    ]

    .sort_values(
        by="impact_score",
        ascending=False
    )

    .head(20)

)

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "../outputs/decision_intelligence_dataset.csv",
    index=False
)

print("\nDecision Intelligence Dataset Saved")

print(
    "\nOutput File: outputs/decision_intelligence_dataset.csv"
)