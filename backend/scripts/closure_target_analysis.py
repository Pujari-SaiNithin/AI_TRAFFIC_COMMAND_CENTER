import pandas as pd

print("=" * 60)
print("ROAD CLOSURE TARGET ANALYSIS")
print("=" * 60)

df = pd.read_csv("../outputs/risk_dataset.csv")

print("\nTARGET DISTRIBUTION")

print(
    df["requires_road_closure"]
    .value_counts()
)

print("\nTARGET PERCENTAGE")

print(
    df["requires_road_closure"]
    .value_counts(normalize=True) * 100
)