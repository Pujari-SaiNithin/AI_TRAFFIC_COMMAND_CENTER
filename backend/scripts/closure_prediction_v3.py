import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

print("=" * 60)
print("ROAD CLOSURE PREDICTION MODEL V3")
print("=" * 60)

# ==================================================
# LOAD DATASET
# ==================================================

df = pd.read_csv(
    "../outputs/closure_model_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# ==================================================
# REMOVE LEAKAGE FEATURE
# ==================================================

if "closure_frequency" in df.columns:
    df = df.drop(
        columns=["closure_frequency"]
    )

# ==================================================
# REMOVE LOCATION POPULARITY FEATURES
# ==================================================

drop_columns = [

    "requires_road_closure",

    "station_frequency",

    "zone_frequency",

    "junction_frequency",

    "event_density"

]

X = df.drop(
    columns=drop_columns
)

y = df["requires_road_closure"]

print("\nFeature Shape")
print(X.shape)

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

print("\nTrain Shape")
print(X_train.shape)

print("\nTest Shape")
print(X_test.shape)

# ==================================================
# RANDOM FOREST
# ==================================================

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=15,
    min_samples_split=10,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

# ==================================================
# PROBABILITIES
# ==================================================

probabilities = model.predict_proba(X_test)[:, 1]

# ==================================================
# THRESHOLD TESTING
# ==================================================

thresholds = [
    0.50,
    0.45,
    0.40,
    0.35,
    0.30
]

results = []

print("\n" + "=" * 60)
print("THRESHOLD COMPARISON")
print("=" * 60)

for threshold in thresholds:

    y_pred = (
        probabilities >= threshold
    )

    accuracy = accuracy_score(
        y_test,
        y_pred
    )

    precision = precision_score(
        y_test,
        y_pred,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        y_pred,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        y_pred,
        zero_division=0
    )

    results.append([
        threshold,
        round(accuracy, 4),
        round(precision, 4),
        round(recall, 4),
        round(f1, 4)
    ])

results_df = pd.DataFrame(
    results,
    columns=[
        "Threshold",
        "Accuracy",
        "Precision",
        "Recall",
        "F1"
    ]
)

print(results_df)

# ==================================================
# BEST THRESHOLD ANALYSIS
# ==================================================

best_threshold = 0.35

print("\n")
print("=" * 60)
print(f"DETAILED ANALYSIS @ THRESHOLD {best_threshold}")
print("=" * 60)

final_pred = (
    probabilities >= best_threshold
)

print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        final_pred
    )
)

print("\nACCURACY")

print(
    accuracy_score(
        y_test,
        final_pred
    )
)

print("\nPRECISION")

print(
    precision_score(
        y_test,
        final_pred
    )
)

print("\nRECALL")

print(
    recall_score(
        y_test,
        final_pred
    )
)

print("\nF1 SCORE")

print(
    f1_score(
        y_test,
        final_pred
    )
)

# ==================================================
# SAVE RESULTS
# ==================================================

results_df.to_csv(
    "../outputs/threshold_comparison.csv",
    index=False
)

print("\nThreshold Results Saved")