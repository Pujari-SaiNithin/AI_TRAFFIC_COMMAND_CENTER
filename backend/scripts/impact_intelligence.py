import pandas as pd
import numpy as np

print("=" * 60)
print("RESOURCE ALLOCATION ENGINE V2")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

impact_df = pd.read_csv(
    "../outputs/impact_dataset.csv"
)

hotspot_summary = pd.read_csv(
    "../outputs/hotspot_summary.csv"
)

print("\nDatasets Loaded")

print("Impact Dataset:", impact_df.shape)
print("Hotspot Summary:", hotspot_summary.shape)

# =====================================================
# REMOVE NOISE CLUSTERS
# =====================================================

impact_df = impact_df[
    impact_df["cluster_id"] != -1
]

print("\nNoise Removed")

print(
    "Remaining Records:",
    len(impact_df)
)

# =====================================================
# NORMALIZATION VALUES
# =====================================================

max_events = hotspot_summary["events"].max()

# =====================================================
# CLUSTER ANALYSIS
# =====================================================

cluster_metrics = []

for cluster_id in sorted(
    impact_df["cluster_id"].unique()
):

    cluster_data = impact_df[
        impact_df["cluster_id"] == cluster_id
    ]

    events = len(cluster_data)

    avg_impact = (
        cluster_data["impact_score"]
        .mean()
    )

    avg_risk = (
        cluster_data["risk_score"]
        .mean()
    )

    critical_ratio = (

        (
            cluster_data["impact_category"]
            .isin(
                [
                    "Critical",
                    "High"
                ]
            )
            .sum()
        )

        / events

    ) * 100

    event_volume_score = (

        events
        / max_events

    ) * 100

    # =================================================
    # DEPLOYMENT SCORE
    # =================================================

    deployment_score = (

        0.60 * event_volume_score

        +

        0.25 * avg_impact

        +

        0.15 * critical_ratio

    )

    cluster_metrics.append({

        "cluster_id": cluster_id,

        "events": events,

        "avg_impact": round(
            avg_impact,
            2
        ),

        "avg_risk": round(
            avg_risk,
            2
        ),

        "critical_ratio": round(
            critical_ratio,
            2
        ),

        "event_volume_score": round(
            event_volume_score,
            2
        ),

        "deployment_score": round(
            deployment_score,
            2
        )

    })

resource_df = pd.DataFrame(
    cluster_metrics
)

print("\nDeployment Scores Created")

# =====================================================
# PRIORITY CLASSIFICATION
# =====================================================

def get_priority(score):

    if score >= 40:
        return "CRITICAL"

    elif score >= 25:
        return "HIGH"

    elif score >= 15:
        return "MEDIUM"

    else:
        return "LOW"

resource_df["priority_dispatch"] = (

    resource_df["deployment_score"]
    .apply(get_priority)

)

# =====================================================
# RESOURCE ALLOCATION
# =====================================================

def allocate_resources(row):

    score = row["deployment_score"]

    events = row["events"]

    # CRITICAL

    if score >= 40:

        officers = 15
        barricades = 8
        diversions = 2
        resolution = 90

    # HIGH

    elif score >= 25:

        officers = 10
        barricades = 5
        diversions = 1
        resolution = 60

    # MEDIUM

    elif score >= 15:

        officers = 6
        barricades = 3
        diversions = 0
        resolution = 30

    # LOW

    else:

        officers = 2
        barricades = 0
        diversions = 0
        resolution = 15

    # =================================================
    # EVENT VOLUME SCALING
    # =================================================

    if events > 400:

        officers += 5
        barricades += 2

    elif events > 250:

        officers += 3
        barricades += 1

    elif events > 100:

        officers += 2

    return pd.Series([

        officers,
        barricades,
        diversions,
        resolution

    ])

resource_df[
    [
        "recommended_officers",
        "recommended_barricades",
        "recommended_diversions",
        "estimated_resolution_minutes"
    ]
] = resource_df.apply(
    allocate_resources,
    axis=1
)

# =====================================================
# SORT BY DEPLOYMENT SCORE
# =====================================================

resource_df = resource_df.sort_values(
    by="deployment_score",
    ascending=False
)

# =====================================================
# TOP DEPLOYMENTS
# =====================================================

print("\nTOP RESOURCE DEPLOYMENTS")

print(

    resource_df.head(20)

)

# =====================================================
# SCORE STATISTICS
# =====================================================

print("\nDEPLOYMENT SCORE STATS")

print(

    resource_df["deployment_score"]
    .describe()

)

# =====================================================
# PRIORITY DISTRIBUTION
# =====================================================

print("\nPRIORITY DISTRIBUTION")

print(

    resource_df["priority_dispatch"]
    .value_counts()

)

# =====================================================
# SAVE
# =====================================================

resource_df.to_csv(
    "../outputs/resource_allocation_plan.csv",
    index=False
)

print("\nResource Allocation Plan Saved")

print(
    "\nOutput File: outputs/resource_allocation_plan.csv"
)