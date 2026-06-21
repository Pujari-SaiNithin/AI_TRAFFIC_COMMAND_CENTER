import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.preprocessing import LabelEncoder

import joblib

print("=" * 60)
print("TRAFFIC CONGESTION PREDICTION V2")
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
# FEATURE SELECTION
# =====================================================

features = [

    "station_frequency",
    "zone_frequency",
    "junction_frequency",

    "event_density",

    "cluster_id",

    "event_cause",
    "priority",
    "event_type",

    "event_hour",
    "event_month",
    "is_weekend"

]

target = "congestion_level"

model_df = df[
    features + [target]
].copy()

# =====================================================
# MISSING VALUES
# =====================================================

model_df = model_df.fillna(0)

print("\nMissing Values Handled")

# =====================================================
# CATEGORICAL ENCODING
# =====================================================

categorical_cols = [

    "event_cause",
    "priority",
    "event_type"

]

feature_encoders = {}

for col in categorical_cols:

    le = LabelEncoder()

    model_df[col] = le.fit_transform(
        model_df[col].astype(str)
    )

    feature_encoders[col] = le

print("\nFeature Encoding Complete")

# =====================================================
# TARGET ENCODING
# =====================================================

target_encoder = LabelEncoder()

y = target_encoder.fit_transform(
    model_df[target]
)

X = model_df.drop(
    columns=[target]
)

print("\nFeature Shape")
print(X.shape)

# =====================================================
# SPLIT
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

print("\nTrain Shape")
print(X_train.shape)

print("\nTest Shape")
print(X_test.shape)

# =====================================================
# MODEL
# =====================================================

model = RandomForestClassifier(

    n_estimators=500,

    max_depth=15,

    min_samples_split=10,

    min_samples_leaf=5,

    class_weight="balanced",

    random_state=42,

    n_jobs=-1

)

# =====================================================
# TRAINING
# =====================================================

model.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

# =====================================================
# PREDICTIONS
# =====================================================

y_pred = model.predict(
    X_test
)

# =====================================================
# EVALUATION
# =====================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)

print("\nACCURACY")
print(round(accuracy, 4))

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
        y_pred,
        target_names=
        target_encoder.classes_
    )
)

# =====================================================
# FEATURE IMPORTANCE
# =====================================================

importance_df = pd.DataFrame({

    "feature": X.columns,

    "importance":
    model.feature_importances_

})

importance_df = (

    importance_df
    .sort_values(
        by="importance",
        ascending=False
    )

)

print("\nTOP FEATURES")

print(
    importance_df.head(20)
)

# =====================================================
# SAVE IMPORTANCE
# =====================================================

importance_df.to_csv(

    "../outputs/congestion_feature_importance_v2.csv",

    index=False

)

# =====================================================
# SAVE MODEL
# =====================================================

joblib.dump(

    model,

    "../models/congestion_model_v2.pkl"

)

joblib.dump(

    target_encoder,

    "../models/congestion_target_encoder_v2.pkl"

)

joblib.dump(

    feature_encoders,

    "../models/congestion_feature_encoders_v2.pkl"

)

print("\nModel Saved")

print(
    "\nmodels/congestion_model_v2.pkl"
)

print(
    "models/congestion_target_encoder_v2.pkl"
)

print(
    "models/congestion_feature_encoders_v2.pkl"
)

print("\nFeature Importance Saved")

print(
    "outputs/congestion_feature_importance_v2.csv"
)