from sqlalchemy import or_

from sqlalchemy.orm import Session

from app.models.incident import Incident

from app.models.incident_intelligence import (
    IncidentIntelligence
)

from app.services.risk_ranking_service import (
    RiskRankingService
)


class IntelligenceQueryRepository:

    @staticmethod
    def get_high_priority(
        db: Session
    ):

        return (

            db.query(
                IncidentIntelligence
            )

            .filter(

                IncidentIntelligence
                .operational_priority
                .in_(
                    [
                        "EMERGENCY",
                        "URGENT"
                    ]
                )

            )

            .order_by(

                IncidentIntelligence
                .escalation_probability
                .desc()

            )

            .all()

        )

    @staticmethod
    def get_live_feed(
        db: Session,
        limit: int = 20
    ):

        results = (

            db.query(
                Incident,
                IncidentIntelligence
            )

            .join(

                IncidentIntelligence,

                Incident.id
                ==
                IncidentIntelligence.incident_id

            )

            .order_by(

                Incident.created_at.desc()

            )

            .limit(limit)

            .all()

        )

        feed = []

        for incident, intelligence in results:

            feed.append({

                "incident_id":
                incident.id,

                "event_type":
                incident.event_type,

                "event_cause":
                incident.event_cause,

                "zone":
                incident.zone,

                "junction":
                incident.junction,

                "priority":
                incident.priority,

                "status":
                incident.status,

                "resolution_category":
                intelligence.resolution_category,

                "congestion_level":
                intelligence.congestion_level,

                "operational_priority":
                intelligence.operational_priority,

                "resource_recommendation":
                intelligence.resource_recommendation,

                "estimated_resolution_minutes":
                intelligence.estimated_resolution_minutes,

                "escalation_probability":
                intelligence.escalation_probability

            })

        return feed

    @staticmethod
    def get_attention_required(
        db: Session
    ):

        results = (

            db.query(
                Incident,
                IncidentIntelligence
            )

            .join(

                IncidentIntelligence,

                Incident.id
                ==
                IncidentIntelligence.incident_id

            )

            .filter(

                or_(

                    IncidentIntelligence
                    .escalation_probability >= 30,

                    IncidentIntelligence
                    .slow_resolution_probability >= 50,

                    IncidentIntelligence
                    .congestion_level
                    .in_(
                        [
                            "High",
                            "Severe"
                        ]
                    ),

                    IncidentIntelligence
                    .operational_priority
                    .in_(
                        [
                            "URGENT",
                            "EMERGENCY"
                        ]
                    )

                )

            )

            .all()

        )

        attention_feed = []

        for incident, intelligence in results:

            attention_feed.append({

                "incident_id":
                incident.id,

                "event_type":
                incident.event_type,

                "event_cause":
                incident.event_cause,

                "zone":
                incident.zone,

                "junction":
                incident.junction,

                "operational_priority":
                intelligence.operational_priority,

                "resolution_category":
                intelligence.resolution_category,

                "congestion_level":
                intelligence.congestion_level,

                "escalation_probability":
                intelligence.escalation_probability,

                "slow_resolution_probability":
                intelligence.slow_resolution_probability,

                "resource_recommendation":
                intelligence.resource_recommendation

            })

        return attention_feed

    @staticmethod
    def get_top_risks(
        db: Session,
        limit: int = 10
    ):

        results = (

            db.query(
                Incident,
                IncidentIntelligence
            )

            .join(

                IncidentIntelligence,

                Incident.id
                ==
                IncidentIntelligence.incident_id

            )

            .all()

        )

        ranked_incidents = []

        for incident, intelligence in results:

            risk_score = (

                RiskRankingService
                .calculate_risk_score(

                    escalation_probability=
                    intelligence.escalation_probability
                    or 0,

                    slow_resolution_probability=
                    intelligence.slow_resolution_probability
                    or 0,

                    congestion_level=
                    intelligence.congestion_level
                    or "Low",

                    operational_priority=
                    intelligence.operational_priority
                    or "MONITOR"
                )

            )

            risk_level = (

                RiskRankingService
                .determine_risk_level(
                    risk_score
                )

            )

            ranked_incidents.append({

                "incident_id":
                incident.id,

                "event_cause":
                incident.event_cause,

                "zone":
                incident.zone,

                "junction":
                incident.junction,

                "risk_score":
                risk_score,

                "risk_level":
                risk_level,

                "operational_priority":
                intelligence.operational_priority,

                "congestion_level":
                intelligence.congestion_level,

                "escalation_probability":
                intelligence.escalation_probability

            })

        ranked_incidents.sort(

            key=lambda x:
            x["risk_score"],

            reverse=True

        )

        return ranked_incidents[:limit]
    

    @staticmethod
    def get_map_incidents(
        db: Session,
        limit: int = 2000
    ):

        results = (

            db.query(
                Incident
            )

            .filter(
                Incident.latitude.isnot(None),
                Incident.longitude.isnot(None)
            )

            .limit(limit)

            .all()

        )

        incidents = []

        for incident in results:

            incidents.append({

                "id":
                incident.id,

                "latitude":
                incident.latitude,

                "longitude":
                incident.longitude,

                "zone":
                incident.zone,

                "junction":
                incident.junction,

                "event_type":
                incident.event_type,

                "event_cause":
                incident.event_cause,

                "priority":
                incident.priority,
                
                "status":
                incident.status

            })

        return incidents
    



    @staticmethod
    def get_map_incidents(
        db: Session,
        limit: int = 5000
    ):

        results = (

            db.query(
                Incident
            )

            .filter(
                Incident.latitude.isnot(None),
                Incident.longitude.isnot(None)
            )

            .limit(limit)

            .all()

        )

        return [

            {

                "id":
                incident.id,

                "latitude":
                incident.latitude,

                "longitude":
                incident.longitude,

                "zone":
                incident.zone,

                "junction":
                incident.junction,

                "event_type":
                incident.event_type,

                "event_cause":
                incident.event_cause,

                "priority":
                incident.priority,

                "status":
                incident.status

            }

            for incident in results

        ]
    

