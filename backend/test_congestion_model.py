from app.services.model_loader import (
    ModelLoader
)

import pandas as pd

ModelLoader.load_models()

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
    ModelLoader.congestion_encoders.items()
):

    df[col] = encoder.transform(
        df[col].astype(str)
    )

prediction = (
    ModelLoader.congestion_model
    .predict(df)
)

print(prediction)