from app.services.feature_engineering_service import (
    FeatureEngineeringService
)


class TestIncident:

    event_type = "unplanned"
    event_cause = "construction"
    priority = "High"


features = (
    FeatureEngineeringService
    .create_features(
        TestIncident()
    )
)

print(features)