from app.models.dispatch_assignment import (
    DispatchAssignment
)


class DispatchPerformanceService:

    @staticmethod
    def get_performance_metrics(
        db
    ):

        assignments = (

            db.query(
                DispatchAssignment
            )

            .all()

        )

        total_assignments = len(
            assignments
        )

        dispatch_times = []
        travel_times = []
        resolution_times = []
        total_times = []

        for assignment in assignments:

            if (
                assignment.assigned_at
                and
                assignment.dispatched_at
            ):

                dispatch_minutes = (

                    assignment.dispatched_at
                    -
                    assignment.assigned_at

                ).total_seconds() / 60

                dispatch_times.append(
                    dispatch_minutes
                )

            if (
                assignment.dispatched_at
                and
                assignment.arrived_at
            ):

                travel_minutes = (

                    assignment.arrived_at
                    -
                    assignment.dispatched_at

                ).total_seconds() / 60

                travel_times.append(
                    travel_minutes
                )

            if (
                assignment.arrived_at
                and
                assignment.resolved_at
            ):

                resolution_minutes = (

                    assignment.resolved_at
                    -
                    assignment.arrived_at

                ).total_seconds() / 60

                resolution_times.append(
                    resolution_minutes
                )

            if (
                assignment.assigned_at
                and
                assignment.resolved_at
            ):

                total_minutes = (

                    assignment.resolved_at
                    -
                    assignment.assigned_at

                ).total_seconds() / 60

                total_times.append(
                    total_minutes
                )

        return {

            "total_assignments":
            total_assignments,

            "average_dispatch_time_minutes":

            round(
                sum(dispatch_times)
                /
                len(dispatch_times),
                2
            )

            if dispatch_times
            else 0,

            "average_travel_time_minutes":

            round(
                sum(travel_times)
                /
                len(travel_times),
                2
            )

            if travel_times
            else 0,

            "average_resolution_time_minutes":

            round(
                sum(resolution_times)
                /
                len(resolution_times),
                2
            )

            if resolution_times
            else 0,

            "average_total_incident_time_minutes":

            round(
                sum(total_times)
                /
                len(total_times),
                2
            )

            if total_times
            else 0

        }