from app.models.incident import Incident

from app.models.incident_intelligence import (
    IncidentIntelligence
)

from app.models.dispatch_assignment import (
    DispatchAssignment
)


class DispatchRepository:

    @staticmethod
    def get_dispatch_center(
        db
    ):

        rows = (

            db.query(

                Incident,

                IncidentIntelligence,

                DispatchAssignment

            )

            .join(

                IncidentIntelligence,

                Incident.id
                ==
                IncidentIntelligence.incident_id

            )

            .outerjoin(

                DispatchAssignment,

                Incident.id
                ==
                DispatchAssignment.incident_id

            )

            .order_by(
                Incident.id.desc()
            )

            .all()

        )

        result = []

        for (
            incident,
            intelligence,
            assignment
        ) in rows:

            result.append({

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
                intelligence.operational_priority,

                "resource_team":
                intelligence.resource_recommendation,

                "dispatch_station":

                assignment.dispatch_station
                if assignment
                else None,

                "station_risk":

                assignment.station_risk
                if assignment
                else None,

                "estimated_dispatch_minutes":

                assignment.estimated_dispatch_minutes
                if assignment
                else None,

                "dispatch_status":

                assignment.dispatch_status
                if assignment
                else "NOT_ASSIGNED"

            })

        return result