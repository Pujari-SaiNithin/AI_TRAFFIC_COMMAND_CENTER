from app.services.feature_engineering_service import (
    FeatureEngineeringService
)

from app.services.inference_service import (
    InferenceService
)

from app.services.decision_engine import (
    DecisionEngine
)

from app.services.resource_recommendation_engine import (
    ResourceRecommendationEngine
)

from app.services.resource_allocation_engine import (
    ResourceAllocationEngine
)

class IntelligenceOrchestrator:

    @staticmethod
    def generate(
        incident,
        db
    ):

        # -----------------------------------
        # FEATURE ENGINEERING
        # -----------------------------------

        features = (

            FeatureEngineeringService
            .create_features(
                incident,
                db
            )

        )

        print("\nFEATURES GENERATED:")
        print(features)

        # -----------------------------------
        # ML INFERENCE
        # -----------------------------------

        predictions = (

            InferenceService
            .predict(
                features
            )

        )

        # -----------------------------------
        # OPERATIONAL RISK SCORE
        # -----------------------------------

        operational_score = (

            DecisionEngine
            .calculate_operational_score(

                escalation_probability=

                predictions[
                    "escalation_probability"
                ],

                slow_resolution_probability=

                predictions[
                    "slow_resolution_probability"
                ],

                congestion_level=

                predictions[
                    "congestion_level"
                ],

                historical_risk_index=

                features[
                    "event_density"
                ]

            )

        )

        # -----------------------------------
        # PRIORITY
        # -----------------------------------

        priority = (

            DecisionEngine
            .determine_priority(
                operational_score
            )

        )

        # -----------------------------------
        # RISK CATEGORY
        # -----------------------------------

        risk_category = (

            DecisionEngine
            .determine_risk_category(
                operational_score
            )

        )

        # -----------------------------------
        # RESOURCE RECOMMENDATION
        # -----------------------------------

        recommendation = (

            ResourceRecommendationEngine
            .recommend(
                incident
            )

        )



        allocation = (
            
            ResourceAllocationEngine
            
            .allocate(
                
                incident,
                
                db
                
            )
        )

        # -----------------------------------
        # FINAL RESPONSE
        # -----------------------------------

        return {

            "risk_score":
            operational_score,

            "risk_category":
            risk_category,

            "escalation_probability":
            predictions[
                "escalation_probability"
            ],

            "slow_resolution_probability":
            predictions[
                "slow_resolution_probability"
            ],

            "resolution_category":
            predictions[
                "resolution_category"
            ],

            "congestion_score":
            predictions[
                "congestion_score"
            ],

            "congestion_level":
            predictions[
                "congestion_level"
            ],

            "operational_priority":
            priority,

            "resource_recommendation":
            recommendation[
                "resource"
            ],

            "estimated_resolution_minutes":
            recommendation[
                "resolution_minutes"
            ],


            "dispatch_station":
            
            allocation[
            "dispatch_station"
            
            ],
            
            "station_risk":
            
            allocation[
                
                "station_risk"
            ],
            
            "estimated_dispatch_minutes":
            
            allocation[
                
                "estimated_dispatch_minutes"
            ],

        }