import pandas as pd
import numpy as np

print("=" * 60)
print("RESOURCE ALLOCATION ENGINE")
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
# HOTSPOT EVENT COUNTS
# =====================================================

max_events = hotspot_summary["events"].max()

hotspot_summary["event_scale"] = (

    hotspot_summary["events"]
    / max_events

) * 100

# =====================================================
# HOTSPOT IMPACT
# =====================================================

cluster_metrics = []

for _, row in hotspot_summary.iterrows():

    cluster_id = row["cluster_id"]

    cluster_events = impact_df[
        impact_df["cluster_id"] == cluster_id
    ]

    if len(cluster_events) == 0:
        continue

    avg_impact = cluster_events[
        "impact_score"
    ].mean()

    avg_risk = cluster_events[
        "risk_score"
    ].mean()

    avg_closure = cluster_events[
        "closure_probability"
    ].mean()

    deployment_score = (

        0.50 * avg_impact

        +

        0.20 * avg_risk

        +

        0.20 * avg_closure

        +

        0.10 * row["event_scale"]

    )

    cluster_metrics.append({

        "cluster_id": cluster_id,

        "events": row["events"],

        "avg_impact": round(avg_impact, 2),

        "avg_risk": round(avg_risk, 2),

        "avg_closure_probability": round(avg_closure, 2),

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
# PRIORITY LEVELS
# =====================================================

def priority_level(score):

    if score >= 70:
        return "CRITICAL"

    elif score >= 55:
        return "HIGH"

    elif score >= 40:
        return "MEDIUM"

    else:
        return "LOW"

resource_df["priority_dispatch"] = (

    resource_df["deployment_score"]
    .apply(priority_level)

)

# =====================================================
# RESOURCE ALLOCATION
# =====================================================

def allocate_resources(row):

    score = row["deployment_score"]

    events = row["events"]

    # LOW

    if score < 40:

        officers = 2
        barricades = 0
        diversions = 0
        resolution = 15

    # MEDIUM

    elif score < 55:

        officers = 5
        barricades = 2
        diversions = 0
        resolution = 30

    # HIGH

    elif score < 70:

        officers = 8
        barricades = 4
        diversions = 1
        resolution = 60

    # CRITICAL

    else:

        officers = 12
        barricades = 6
        diversions = 1
        resolution = 90

    # Event Volume Scaling

    if events > 300:

        officers += 4
        barricades += 2

    elif events > 150:

        officers += 2
        barricades += 1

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
# SORT
# =====================================================

resource_df = resource_df.sort_values(

    by="deployment_score",
    ascending=False

)

# =====================================================
# OUTPUT
# =====================================================

print("\nTOP RESOURCE DEPLOYMENTS")

print(

    resource_df.head(20)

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