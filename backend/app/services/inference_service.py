import pandas as pd

from app.services.model_loader import ModelLoader


class InferenceService:

    @staticmethod
    def predict(features: dict):

        escalation_model = (
            ModelLoader.escalation_model
        )

        resolution_model = (
            ModelLoader.resolution_model
        )

        congestion_model = (
            ModelLoader.congestion_model
        )

        escalation_encoders = (
            ModelLoader.escalation_encoders
        )

        resolution_encoders = (
            ModelLoader.resolution_encoders
        )

        congestion_encoders = (
            ModelLoader.congestion_encoders
        )

        resolution_target_encoder = (
            ModelLoader.resolution_target_encoder
        )

        feature_df = pd.DataFrame(
            [features]
        )

        # ----------------------------------
        # ESCALATION
        # ----------------------------------

        escalation_df = feature_df.copy()

        for col, encoder in escalation_encoders.items():

            escalation_df[col] = (
                encoder.transform(
                    escalation_df[col].astype(str)
                )
            )

        escalation_probability = (

            escalation_model
            .predict_proba(
                escalation_df
            )[:, 1][0]

        ) * 100

        # ----------------------------------
        # RESOLUTION
        # ----------------------------------

        resolution_df = feature_df.copy()

        for col, encoder in resolution_encoders.items():

            resolution_df[col] = (
                encoder.transform(
                    resolution_df[col].astype(str)
                )
            )

        resolution_prediction = (

            resolution_model
            .predict(
                resolution_df
            )

        )

        resolution_category = (

            resolution_target_encoder
            .inverse_transform(
                resolution_prediction
            )[0]

        )

        resolution_probabilities = (

            resolution_model
            .predict_proba(
                resolution_df
            )

        )

        slow_resolution_probability = (

            resolution_probabilities.max()

        ) * 100

        # ----------------------------------
        # CONGESTION
        # ----------------------------------

        congestion_df = feature_df.copy()

        for col, encoder in congestion_encoders.items():

            congestion_df[col] = (
                encoder.transform(
                    congestion_df[col].astype(str)
                )
            )

        congestion_prediction = (

            congestion_model.predict(
                congestion_df
            )[0]

        )


        congestion_level = (

            ModelLoader
            .congestion_target_encoder
            .inverse_transform(
                [congestion_prediction]
            )[0]

        )

        return {

            "escalation_probability":
            float(
                round(
                    escalation_probability,
                    2
                )
            ),

            "slow_resolution_probability":
            float(
                round(
                    slow_resolution_probability,
                    2
                )
            ),
            
            "congestion_score":
            int(
                
                congestion_prediction
            ),
            "congestion_level":
            congestion_level,

            "resolution_category":
            resolution_category

        }