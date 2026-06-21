from app.services.model_loader import (
    ModelLoader
)

import joblib
import pandas as pd


ModelLoader.load_models()

target_encoder = joblib.load(
    r"D:\AI_Traffic_Command_Center\models\resolution_target_encoder.pkl"
)

features = {

    "station_frequency": 1,
    "zone_frequency": 1,
    "junction_frequency": 1,
    "event_density": 1,
    "cluster_id": 0,

    "event_cause": "accident",
    "priority": "High",
    "event_type": "unplanned",

    "event_hour": 18,
    "event_month": 6,
    "is_weekend": 0
}

df = pd.DataFrame([features])

for col, encoder in (
    ModelLoader.resolution_encoders.items()
):

    df[col] = encoder.transform(
        df[col].astype(str)
    )

prediction = (
    ModelLoader.resolution_model
    .predict(df)
)

decoded_prediction = (
    target_encoder.inverse_transform(
        prediction
    )
)

print("\nRAW PREDICTION:")
print(prediction)

print("\nDECODED PREDICTION:")
print(decoded_prediction)