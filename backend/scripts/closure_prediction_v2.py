import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

print("=" * 60)
print("ROAD CLOSURE PREDICTION MODEL V2")
print("=" * 60)

# ----------------------------------
# Load Dataset
# ----------------------------------

df = pd.read_csv(
    "../outputs/closure_model_dataset.csv"
)

print("\nDataset Loaded")
print(df.shape)

# ----------------------------------
# Remove Leakage Feature
# ----------------------------------

if "closure_frequency" in df.columns:
    df = df.drop(
        columns=["closure_frequency"]
    )

print("\nLeakage Feature Removed")

# ----------------------------------
# Feature Selection V2
# ----------------------------------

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

# ----------------------------------
# Train Test Split
# ----------------------------------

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

# ----------------------------------
# Model
# ----------------------------------

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

# ----------------------------------
# Predictions
# ----------------------------------

y_pred = model.predict(X_test)

# ----------------------------------
# Metrics
# ----------------------------------

print("\nACCURACY")

print(
    accuracy_score(
        y_test,
        y_pred
    )
)

print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        y_pred
    )
)

print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        y_pred
    )
)

# ----------------------------------
# Feature Importance
# ----------------------------------

importance_df = pd.DataFrame({
    "feature": X.columns,
    "importance": model.feature_importances_
})

importance_df = (
    importance_df
    .sort_values(
        by="importance",
        ascending=False
    )
)

print("\nTOP 20 FEATURES")

print(
    importance_df.head(20)
)

# ----------------------------------
# Save Feature Importance
# ----------------------------------

importance_df.to_csv(
    "../outputs/feature_importance_v2.csv",
    index=False
)

print("\nFeature Importance Saved")