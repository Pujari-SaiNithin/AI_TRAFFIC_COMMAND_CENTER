import pandas as pd
import numpy as np

print("=" * 60)
print("RISK INTELLIGENCE ENGINE V2")
print("=" * 60)

# ----------------------------------
# Load Dataset
# ----------------------------------

df = pd.read_csv("../outputs/clean_feature_dataset.csv")

print("\nDataset Loaded")
print(df.shape)

# ----------------------------------
# Event Cause Risk Mapping
# ----------------------------------

cause_risk_map = {
    "vip_movement": 10,
    "public_event": 9,
    "procession": 8,
    "construction": 8,
    "protest": 8,
    "tree_fall": 7,
    "accident": 6,
    "water_logging": 5,
    "congestion": 5,
    "road_conditions": 4,
    "vehicle_breakdown": 3,
    "others": 3,
    "pot_holes": 2,
    "Debris": 2,
    "debris": 2,
    "Fog / Low Visibility": 4,
    "test_demo": 1
}

df["cause_risk"] = (
    df["event_cause"]
    .map(cause_risk_map)
    .fillna(3)
)

# ----------------------------------
# Risk Components
# ----------------------------------

# Priority Risk (25)
priority_risk = (
    df["priority_encoded"] * 25
)

# Closure Risk (40)
closure_risk = (
    df["closure_frequency"] * 40
)

# Zone Activity Risk (15)
zone_risk = (
    (df["zone_frequency"] / df["zone_frequency"].max()) * 15
)

# Station Activity Risk (10)
station_risk = (
    (df["station_frequency"] / df["station_frequency"].max()) * 10
)

# Event Cause Risk (10)
cause_risk = (
    (df["cause_risk"] / 10) * 10
)

# ----------------------------------
# Final Risk Score
# ----------------------------------

df["risk_score"] = (
    priority_risk
    + closure_risk
    + zone_risk
    + station_risk
    + cause_risk
)

df["risk_score"] = (
    df["risk_score"]
    .clip(0, 100)
    .round(2)
)

# ----------------------------------
# Risk Category
# ----------------------------------

def risk_category(score):

    if score >= 71:
        return "Critical"

    elif score >= 51:
        return "High"

    elif score >= 31:
        return "Medium"

    return "Low"


df["risk_category"] = (
    df["risk_score"]
    .apply(risk_category)
)

# ----------------------------------
# Risk Distribution
# ----------------------------------

print("\nRISK DISTRIBUTION")

print(
    df["risk_category"]
    .value_counts()
)

# ----------------------------------
# Top Risk Events
# ----------------------------------

top_risk = (
    df[
        [
            "event_cause",
            "priority",
            "closure_frequency",
            "risk_score",
            "risk_category"
        ]
    ]
    .sort_values(
        by="risk_score",
        ascending=False
    )
)

print("\nTOP RISK EVENTS")

print(
    top_risk.head(20)
)

# ----------------------------------
# Save Dataset
# ----------------------------------

df.to_csv(
    "../outputs/risk_dataset.csv",
    index=False
)

print("\nRisk Dataset Saved Successfully")