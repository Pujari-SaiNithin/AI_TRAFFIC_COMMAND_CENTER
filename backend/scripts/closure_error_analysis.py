import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("=" * 60)
print("CLOSURE ERROR ANALYSIS")
print("=" * 60)

# ==================================================
# LOAD DATASET
# ==================================================

df = pd.read_csv("../outputs/closure_model_dataset.csv")

# Keep original copy
original_df = df.copy()

# ==================================================
# REMOVE LEAKAGE
# ==================================================

if "closure_frequency" in df.columns:
    df = df.drop(columns=["closure_frequency"])

# ==================================================
# FEATURES USED IN V3
# ==================================================

drop_columns = [

    "requires_road_closure",

    "station_frequency",

    "zone_frequency",

    "junction_frequency",

    "event_density"

]

X = df.drop(columns=drop_columns)

y = df["requires_road_closure"]

# ==================================================
# TRAIN TEST SPLIT
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ==================================================
# MODEL
# ==================================================

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=15,
    min_samples_split=10,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ==================================================
# PROBABILITIES
# ==================================================

probabilities = model.predict_proba(X_test)[:, 1]

threshold = 0.35

predictions = (
    probabilities >= threshold
)

# ==================================================
# REBUILD TEST DATASET
# ==================================================

test_df = X_test.copy()

test_df["actual"] = y_test.values
test_df["predicted"] = predictions

# ==================================================
# FALSE NEGATIVES
# ==================================================

false_negatives = test_df[
    (test_df["actual"] == True)
    &
    (test_df["predicted"] == False)
]

print("\nFALSE NEGATIVES")
print(len(false_negatives))

# ==================================================
# EVENT CAUSE ANALYSIS
# ==================================================

event_columns = [
    col
    for col in false_negatives.columns
    if col.startswith("event_cause_")
]

event_counts = {}

for col in event_columns:

    count = false_negatives[col].sum()

    if count > 0:
        event_counts[col] = count

event_counts = (
    pd.Series(event_counts)
    .sort_values(ascending=False)
)

print("\nMISSED EVENT TYPES")

print(event_counts.head(20))

# ==================================================
# PRIORITY ANALYSIS
# ==================================================

priority_columns = [
    col
    for col in false_negatives.columns
    if col.startswith("priority_")
]

priority_counts = {}

for col in priority_columns:

    count = false_negatives[col].sum()

    if count > 0:
        priority_counts[col] = count

priority_counts = (
    pd.Series(priority_counts)
    .sort_values(ascending=False)
)

print("\nMISSED PRIORITY TYPES")

print(priority_counts)

# ==================================================
# EVENT TYPE ANALYSIS
# ==================================================

event_type_columns = [
    col
    for col in false_negatives.columns
    if col.startswith("event_type_")
]

event_type_counts = {}

for col in event_type_columns:

    count = false_negatives[col].sum()

    if count > 0:
        event_type_counts[col] = count

event_type_counts = (
    pd.Series(event_type_counts)
    .sort_values(ascending=False)
)

print("\nMISSED EVENT TYPE")

print(event_type_counts)