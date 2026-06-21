import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("=" * 60)
print("FEATURE IMPORTANCE ANALYSIS")
print("=" * 60)

df = pd.read_csv("../outputs/closure_model_dataset.csv")

# Remove leakage feature

if "closure_frequency" in df.columns:
    df = df.drop(columns=["closure_frequency"])

X = df.drop(columns=["requires_road_closure"])

y = df["requires_road_closure"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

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

importance_df.to_csv(
    "../outputs/feature_importance.csv",
    index=False
)

print("\nFeature Importance Saved")