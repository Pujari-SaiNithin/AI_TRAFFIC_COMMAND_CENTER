import pandas as pd
import numpy as np

print("=" * 60)
print("ESCALATION TARGET CREATION")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/congestion_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# =====================================================
# ESCALATION TARGET
# =====================================================

df["escalated"] = np.where(

    (

        (df["impact_category"] == "Critical")

        |

        (df["congestion_level"] == "Severe")

        |

        (

            (df["closure_probability"] > 70)

            &

            (df["risk_score"] > 60)

        )

    ),

    1,

    0

)

print("\nEscalation Target Created")

# =====================================================
# DISTRIBUTION
# =====================================================

print("\nESCALATION DISTRIBUTION")

print(
    df["escalated"]
    .value_counts()
)

print("\nESCALATION PERCENTAGE")

print(
    round(
        df["escalated"].value_counts(normalize=True) * 100,
        2
    )
)

# =====================================================
# SAVE
# =====================================================

df.to_csv(
    "../outputs/escalation_dataset.csv",
    index=False
)

print("\nDataset Saved")

print(
    "\nOutput File: outputs/escalation_dataset.csv"
)



print("\nESCALATED EVENT CAUSES")

print(
    df[df["escalated"] == 1]
    ["event_cause"]
    .value_counts()
)