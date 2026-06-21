import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[3]

MODELS_DIR = BASE_DIR / "models"


class ModelLoader:

    congestion_model = None
    escalation_model = None
    resolution_model = None

    congestion_encoders = None
    congestion_target_encoder = None
    escalation_encoders = None
    resolution_encoders = None
    resolution_target_encoder = None

    @classmethod
    def load_models(cls):

        # -----------------------------------
        # CONGESTION
        # -----------------------------------

        if cls.congestion_model is None:

            cls.congestion_model = joblib.load(
                MODELS_DIR / "congestion_model_v2.pkl"
            )

            
        if cls.congestion_target_encoder is None:

            cls.congestion_target_encoder = joblib.load(
                MODELS_DIR / "congestion_target_encoder_v2.pkl"
            )


        if cls.congestion_encoders is None:

            cls.congestion_encoders = joblib.load(
                MODELS_DIR / "congestion_feature_encoders_v2.pkl"
            )

        # -----------------------------------
        # ESCALATION
        # -----------------------------------

        if cls.escalation_model is None:

            cls.escalation_model = joblib.load(
                MODELS_DIR / "escalation_model.pkl"
            )

        if cls.escalation_encoders is None:

            cls.escalation_encoders = joblib.load(
                MODELS_DIR / "escalation_feature_encoders.pkl"
            )

        # -----------------------------------
                # RESOLUTION
        # -----------------------------------

        if cls.resolution_model is None:

            cls.resolution_model = joblib.load(
                MODELS_DIR / "resolution_model.pkl"
            )

        if cls.resolution_target_encoder is None:

            cls.resolution_target_encoder = joblib.load(
                MODELS_DIR / "resolution_target_encoder.pkl"
        )

        if cls.resolution_encoders is None:

            cls.resolution_encoders = joblib.load(
                MODELS_DIR / "resolution_feature_encoders.pkl"
        )