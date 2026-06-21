from sqlalchemy import func

from app.models.incident import Incident


class EventIntelligenceService:

    @staticmethod
    def get_event_intelligence(db):

        total_events = (
            db.query(Incident)
            .count()
        )

        planned_events = (

            db.query(Incident)

            .filter(
                Incident.event_type == "planned"
            )

            .count()

        )

        unplanned_events = (

            db.query(Incident)

            .filter(
                Incident.event_type == "unplanned"
            )

            .count()

        )

        planned_percentage = round(

            (
                planned_events
                / total_events
            ) * 100,

            2

        ) if total_events else 0

        unplanned_percentage = round(

            (
                unplanned_events
                / total_events
            ) * 100,

            2

        ) if total_events else 0

        top_causes = (

            db.query(

                Incident.event_cause,

                func.count(
                    Incident.id
                ).label(
                    "count"
                )

            )

            .group_by(
                Incident.event_cause
            )

            .order_by(
                func.count(
                    Incident.id
                ).desc()
            )

            .limit(10)

            .all()

        )

        return {

            "total_events":
            total_events,

            "planned_events":
            planned_events,

            "unplanned_events":
            unplanned_events,

            "planned_percentage":
            planned_percentage,

            "unplanned_percentage":
            unplanned_percentage,

            "top_event_causes": [

                {

                    "event_cause":
                    cause,

                    "count":
                    count

                }

                for cause, count in top_causes

            ]

        }