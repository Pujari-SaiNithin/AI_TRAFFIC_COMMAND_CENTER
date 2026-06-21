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
print("INCIDENT ESCALATION PREDICTION")
print("=" * 60)

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv(
    "../outputs/escalation_dataset.csv"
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

target = "escalated"

model_df = df[
    features + [target]
].copy()

# =====================================================
# MISSING VALUES
# =====================================================

model_df = model_df.fillna(0)

print("\nMissing Values Handled")

# =====================================================
# ENCODE CATEGORICAL FEATURES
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
# FEATURES / TARGET
# =====================================================

X = model_df.drop(
    columns=[target]
)

y = model_df[target]

print("\nFeature Shape")
print(X.shape)

# =====================================================
# TRAIN TEST SPLIT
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

    oob_score=True,

    random_state=42,

    n_jobs=-1

)

# =====================================================
# TRAIN
# =====================================================

model.fit(
    X_train,
    y_train
)

print("\nModel Training Complete")

print("\nOOB SCORE")
print(
    round(
        model.oob_score_,
        4
    )
)

# =====================================================
# PREDICT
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
        y_pred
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
# ESCALATION PROBABILITY
# =====================================================

all_probabilities = (

    model.predict_proba(X)[:, 1]

) * 100

df["escalation_probability"] = (

    all_probabilities
    .round(2)

)

print("\nESCALATION PROBABILITY STATS")

print(
    df["escalation_probability"]
    .describe()
)

# =====================================================
# ESCALATION RISK
# =====================================================

def escalation_risk(prob):

    if prob >= 80:
        return "Critical"

    elif prob >= 60:
        return "High"

    elif prob >= 30:
        return "Medium"

    else:
        return "Low"


df["escalation_risk"] = (

    df["escalation_probability"]
    .apply(escalation_risk)

)

print("\nESCALATION RISK DISTRIBUTION")

print(
    df["escalation_risk"]
    .value_counts()
)

# =====================================================
# TOP ESCALATION INCIDENTS
# =====================================================

print("\nTOP ESCALATION INCIDENTS")

print(

    df[
        [
            "event_cause",
            "priority",
            "impact_score",
            "congestion_level",
            "escalation_probability",
            "escalation_risk"
        ]
    ]

    .sort_values(
        by="escalation_probability",
        ascending=False
    )

    .head(20)

)

# =====================================================
# SAVE DATASET
# =====================================================

df.to_csv(

    "../outputs/escalation_probability_dataset.csv",

    index=False

)

# =====================================================
# SAVE FEATURE IMPORTANCE
# =====================================================

importance_df.to_csv(

    "../outputs/escalation_feature_importance.csv",

    index=False

)

# =====================================================
# SAVE MODEL
# =====================================================

joblib.dump(

    model,

    "../models/escalation_model.pkl"

)

joblib.dump(

    feature_encoders,

    "../models/escalation_feature_encoders.pkl"

)

print("\nModel Saved")

print(
    "\nmodels/escalation_model.pkl"
)

print(
    "models/escalation_feature_encoders.pkl"
)

print("\nFiles Saved")

print(
    "outputs/escalation_probability_dataset.csv"
)

print(
    "outputs/escalation_feature_importance.csv"
)