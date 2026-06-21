import pandas as pd

print("=" * 60)
print("RESOURCE RECOMMENDATION ENGINE")
print("=" * 60)

# ----------------------------------
# Load Hotspot Summary
# ----------------------------------

df = pd.read_csv("../outputs/hotspot_summary.csv")

print("\nDataset Loaded")
print(df.shape)

# ----------------------------------
# Deployment Score
# ----------------------------------

max_events = df["events"].max()

df["normalized_events"] = (
    df["events"] / max_events
) * 100

df["deployment_score"] = (
    (0.5 * df["avg_risk"])
    +
    (0.3 * df["max_risk"])
    +
    (0.2 * df["normalized_events"])
)

df["deployment_score"] = (
    df["deployment_score"]
    .round(2)
)

print("\nDeployment Score Created")


# ----------------------------------
# Risk Level
# ----------------------------------

def get_risk_level(score):

    if score >= 70:
        return "Critical"

    elif score >= 55:
        return "High"

    elif score >= 35:
        return "Medium"

    else:
        return "Low"


df["risk_level"] = (
    df["deployment_score"]
    .apply(get_risk_level)
)

# ----------------------------------
# Resource Recommendation
# ----------------------------------

def recommend_resources(row):

    score = row["deployment_score"]

    if score >= 70:

        return pd.Series([
            20,
            10,
            2,
            1
        ])

    elif score >= 55:

        return pd.Series([
            12,
            6,
            1,
            2
        ])

    elif score >= 35:

        return pd.Series([
            6,
            3,
            0,
            3
        ])

    else:

        return pd.Series([
            2,
            0,
            0,
            4
        ])

df[
    [
        "recommended_officers",
        "recommended_barricades",
        "recommended_diversions",
        "deployment_priority"
    ]
] = df.apply(
    recommend_resources,
    axis=1
)

# ----------------------------------
# Sort By Priority
# ----------------------------------

df = df.sort_values(
    by=[
        "deployment_priority",
        "avg_risk"
    ],
    ascending=[
        True,
        False
    ]
)

# ----------------------------------
# Preview
# ----------------------------------

print("\nRESOURCE RECOMMENDATIONS")

print(
    df[
        [
            "cluster_id",
            "events",
            "avg_risk",
            "max_risk",
            "deployment_score",
            "risk_level",
            "recommended_officers",
            "recommended_barricades",
            "recommended_diversions"
        ]
    ].head(20)
)

# ----------------------------------
# Save
# ----------------------------------

df.to_csv(
    "../outputs/resource_recommendations.csv",
    index=False
)

print("\nResource Recommendations Saved")