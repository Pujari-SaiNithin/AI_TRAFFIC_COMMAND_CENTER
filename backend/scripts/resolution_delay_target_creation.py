import pandas as pd
import numpy as np

print("=" * 60)
print("RESOLUTION DELAY TARGET CREATION")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/resolution_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# =====================================================
# TARGET
# =====================================================

df["slow_resolution"] = np.where(

    df["resolution_minutes"] > 120,

    1,

    0

)

print("\nTarget Created")

# =====================================================
# DISTRIBUTION
# =====================================================

print("\nTARGET DISTRIBUTION")

print(
    df["slow_resolution"]
    .value_counts()
)

print("\nTARGET PERCENTAGE")

print(
    round(
        df["slow_resolution"]
        .value_counts(normalize=True) * 100,
        2
    )
)

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "../outputs/resolution_delay_dataset.csv",
    index=False
)

print("\nDataset Saved")

print(
    "\nOutput File: outputs/resolution_delay_dataset.csv"
)