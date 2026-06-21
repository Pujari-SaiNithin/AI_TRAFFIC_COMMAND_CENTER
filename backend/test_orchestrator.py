from app.services.model_loader import (
    ModelLoader
)

from app.services.intelligence_orchestrator import (
    IntelligenceOrchestrator
)

ModelLoader.load_models()


class TestIncident:

    event_type = "unplanned"
    event_cause = "accident"
    priority = "High"
    zone = "West Zone"
    junction = "Hitech City"


result = (
    IntelligenceOrchestrator.generate(
        TestIncident()
    )
)

print(result)