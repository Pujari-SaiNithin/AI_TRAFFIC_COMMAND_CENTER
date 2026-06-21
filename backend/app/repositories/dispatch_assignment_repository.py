from datetime import datetime

from app.models.dispatch_assignment import (
    DispatchAssignment
)


class DispatchAssignmentRepository:

    @staticmethod
    def create(
        db,
        assignment_data
    ):

        assignment = (

            DispatchAssignment(
                **assignment_data
            )

        )

        db.add(
            assignment
        )

        db.commit()

        db.refresh(
            assignment
        )

        return assignment

    @staticmethod
    def update_status(
        db,
        assignment_id,
        status
    ):

        assignment = (

            db.query(
                DispatchAssignment
            )

            .filter(
                DispatchAssignment.id
                ==
                assignment_id
            )

            .first()

        )

        if not assignment:

            return None

        # -------------------------
        # UPDATE STATUS
        # -------------------------

        assignment.dispatch_status = status

        # -------------------------
        # TIMELINE TRACKING
        # -------------------------

        if (
            status == "DISPATCHED"
            and
            assignment.dispatched_at is None
        ):

            assignment.dispatched_at = (
                datetime.utcnow()
            )

        elif (
            status == "ARRIVED"
            and
            assignment.arrived_at is None
        ):

            assignment.arrived_at = (
                datetime.utcnow()
            )

        elif (
            status == "RESOLVED"
            and
            assignment.resolved_at is None
        ):

            assignment.resolved_at = (
                datetime.utcnow()
            )

        db.commit()

        db.refresh(
            assignment
        )

        return assignment