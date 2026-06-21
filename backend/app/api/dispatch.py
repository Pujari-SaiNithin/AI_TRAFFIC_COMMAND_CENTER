from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.repositories.dispatch_assignment_repository import (
    DispatchAssignmentRepository
)

from app.services.dispatch_performance_service import (
    DispatchPerformanceService
)

router = APIRouter(
    prefix="/dispatch",
    tags=["Dispatch"]
)


@router.patch("/{assignment_id}/status")
def update_dispatch_status(
    assignment_id: int,
    payload: dict,
    db: Session = Depends(get_db)
):

    status = payload.get(
        "dispatch_status"
    )

    valid_statuses = [

        "ASSIGNED",
        "DISPATCHED",
        "ARRIVED",
        "RESOLVED"

    ]

    if status not in valid_statuses:

        raise HTTPException(

            status_code=400,

            detail=
            f"Status must be one of {valid_statuses}"

        )

    assignment = (

        DispatchAssignmentRepository
        .update_status(

            db,

            assignment_id,

            status

        )

    )

    if not assignment:

        raise HTTPException(

            status_code=404,

            detail="Assignment not found"

        )

    return {

        "assignment_id":
        assignment.id,

        "incident_id":
        assignment.incident_id,

        "dispatch_status":
        assignment.dispatch_status

    }


@router.get("/performance")
def get_dispatch_performance(
    db: Session = Depends(get_db)
):

    return (

        DispatchPerformanceService
        .get_performance_metrics(
            db
        )

    )