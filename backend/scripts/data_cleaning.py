import pandas as pd
import os

print("=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Load feature dataset
df = pd.read_csv("../outputs/feature_dataset.csv")

print("\nOriginal Shape:")
print(df.shape)

# -----------------------------
# Remove Useless Columns
# -----------------------------

columns_to_drop = [
    "map_file",
    "comment",
    "meta_data"
]

df.drop(
    columns=columns_to_drop,
    inplace=True,
    errors="ignore"
)

print("\nUseless Columns Removed")

# -----------------------------
# Fill Missing Values
# -----------------------------

df["zone"] = df["zone"]
df["junction"] = df["junction"]

df["priority"] = df["priority"].fillna("Low")

print("\nMissing Values Filled")

# -----------------------------
# Verify Missing Values
# -----------------------------

print("\nTop Missing Values:")

missing = (
    df.isnull()
      .sum()
      .sort_values(ascending=False)
)

print(missing.head(20))

# -----------------------------
# Save Clean Dataset
# -----------------------------

os.makedirs("../outputs", exist_ok=True)

df.to_csv(
    "../outputs/clean_feature_dataset.csv",
    index=False
)

print("\nClean Dataset Saved")

print("\nFinal Shape:")
print(df.shape)