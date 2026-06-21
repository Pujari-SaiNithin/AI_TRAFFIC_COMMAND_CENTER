import pandas as pd
import numpy as np

print("=" * 60)
print("DECISION INTELLIGENCE ENGINE V2")
print("=" * 60)

# =====================================================
# LOAD DATASETS
# =====================================================

impact_df = pd.read_csv(
    "../outputs/impact_dataset.csv"
)

congestion_df = pd.read_csv(
    "../outputs/congestion_dataset.csv"
)

escalation_df = pd.read_csv(
    "../outputs/escalation_probability_dataset.csv"
)

resolution_df = pd.read_csv(
    "../outputs/resolution_delay_prediction_dataset.csv"
)

print("\nDatasets Loaded")

print("Impact:", impact_df.shape)
print("Congestion:", congestion_df.shape)
print("Escalation:", escalation_df.shape)
print("Resolution:", resolution_df.shape)

# =====================================================
# KEEP ONLY REQUIRED COLUMNS
# =====================================================

congestion_df = congestion_df[
    [
        "id",
        "congestion_score",
        "congestion_level"
    ]
]

escalation_df = escalation_df[
    [
        "id",
        "escalation_probability",
        "escalation_risk"
    ]
]

resolution_df = resolution_df[
    [
        "id",
        "slow_resolution_probability"
    ]
]

# =====================================================
# MERGE BY INCIDENT ID
# =====================================================

df = impact_df.merge(

    congestion_df,

    on="id",

    how="left"

)

df = df.merge(

    escalation_df,

    on="id",

    how="left"

)

df = df.merge(

    resolution_df,

    on="id",

    how="left"

)

print("\nDataset Merged")
print(df.shape)

# =====================================================
# FILL MISSING VALUES
# =====================================================

df["resolution_prediction_available"] = (
    df["slow_resolution_probability"]
    .notnull()
)

median_delay = (
    resolution_df["slow_resolution_probability"]
    .median()
)

df["slow_resolution_probability"] = (
    df["slow_resolution_probability"]
    .fillna(median_delay)
)

df["escalation_probability"] = (

    df["escalation_probability"]
    .fillna(0)

)

df["escalation_risk"] = (

    df["escalation_risk"]
    .fillna("Low")

)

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

        impact >= 80

        or

        closure >= 85

        or

        escalation >= 85

    ):

        return "EMERGENCY"

    elif (

        congestion == "Severe"

        or

        delay >= 70

        or

        impact >= 60

    ):

        return "URGENT"

    elif impact >= 40:

        return "DISPATCH"

    else:

        return "MONITOR"

df["operational_priority"] = (

    df.apply(
        get_priority,
        axis=1
    )

)

print("\nOperational Priority Created")

# =====================================================
# COMMAND CENTER STATUS
# =====================================================

status_map = {

    "EMERGENCY":
    "Immediate Command Action",

    "URGENT":
    "Rapid Response Required",

    "DISPATCH":
    "Field Team Dispatch",

    "MONITOR":
    "Monitoring"

}

df["command_center_status"] = (

    df["operational_priority"]
    .map(status_map)

)

# =====================================================
# RESOURCE RECOMMENDATION
# =====================================================

def allocate_resources(priority):

    if priority == "EMERGENCY":

        return pd.Series([

            15,
            8,
            2,
            "YES",
            "YES",
            "ZONE_SUPERVISOR"

        ])

    elif priority == "URGENT":

        return pd.Series([

            10,
            5,
            1,
            "YES",
            "NO",
            "SHIFT_INCHARGE"

        ])

    elif priority == "DISPATCH":

        return pd.Series([

            5,
            2,
            0,
            "NO",
            "NO",
            "CONTROL_ROOM"

        ])

    else:

        return pd.Series([

            2,
            0,
            0,
            "NO",
            "NO",
            "NONE"

        ])

df[
    [
        "recommended_officers",
        "recommended_barricades",
        "recommended_diversions",
        "public_alert_required",
        "escalation_required",
        "escalate_to"
    ]
] = (

    df["operational_priority"]
    .apply(
        allocate_resources
    )

)

print("\nResource Recommendations Created")

# =====================================================
# ACTION GENERATOR
# =====================================================

def generate_action(row):

    return (

        f"Deploy {row['recommended_officers']} officers | "

        f"{row['recommended_barricades']} barricades | "

        f"Diversions: {row['recommended_diversions']} | "

        f"Escalate To: {row['escalate_to']}"

    )

df["recommended_action"] = (

    df.apply(
        generate_action,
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
# TOP EMERGENCIES
# =====================================================

print("\nTOP EMERGENCY INCIDENTS")

print(

    df[
        df["operational_priority"]
        == "EMERGENCY"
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