from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.crud import result_crud, activity_crud, activity_step_result_crud
from app.schemas.result import ResultCreate, ResultUpdate, ResultResponse, ResultList
from app.schemas.activity_step_result import (
    ResultWithStepsCreate,
    ResultWithStepsResponse,
    ActivityStepResultResponse,
    ActivityStepResultUpdate,
)
from app.core.deps import get_current_user, get_current_therapist
from app.models.user import User
from app.models.result import Result
from config.database import get_db

router = APIRouter()


@router.post(
    "/",
    response_model=ResultResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new result",
    description="Create a new result for an activity (authenticated users)"
)
def create_result(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    result_in: ResultCreate
) -> ResultResponse:
    """
    Create a new result with the following information:
    - **activity_id**: ID of the associated activity
    - **status**: result status (success, partial, failed)
    - **strength**: strength measurement (optional)
    - **duration_time**: duration of the activity (optional)
    - **sensor_state**: JSON string with FSR sensor data (optional)
    """
    # Verify activity exists
    activity = activity_crud.get(db, id=result_in.activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )

    result = result_crud.create(db, obj_in=result_in)
    return result


@router.get(
    "/",
    response_model=ResultList,
    summary="Get all results",
    description="Retrieve a paginated list of all results (authenticated users)"
)
def read_results(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of records to return")
) -> ResultList:
    """
    Retrieve all results with pagination:
    - **skip**: number of records to skip (default: 0)
    - **limit**: maximum number of records to return (default: 100)
    """
    results = result_crud.get_multi(db, skip=skip, limit=limit)
    total = result_crud.get_count(db)
    return ResultList(total=total, results=results)


@router.get(
    "/activity/{activity_id}",
    response_model=List[ResultResponse],
    summary="Get results by activity",
    description="Retrieve all results for a specific activity (authenticated users)"
)
def read_results_by_activity(
    activity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[ResultResponse]:
    """
    Retrieve results for a specific activity:
    - **activity_id**: ID of the activity
    """
    results = result_crud.get_by_activity(db, activity_id=activity_id, skip=skip, limit=limit)
    return results


@router.get(
    "/status/{status}",
    response_model=List[ResultResponse],
    summary="Get results by status",
    description="Retrieve all results with a specific status (authenticated users)"
)
def read_results_by_status(
    status: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[ResultResponse]:
    """
    Retrieve results by status:
    - **status**: result status (success, partial, failed)
    """
    valid_statuses = ["success", "partial", "failed"]
    if status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Status must be one of: {', '.join(valid_statuses)}"
        )

    results = result_crud.get_by_status(db, status=status, skip=skip, limit=limit)
    return results


@router.get(
    "/{result_id}",
    response_model=ResultResponse,
    summary="Get result by ID",
    description="Retrieve a specific result by its ID (authenticated users)"
)
def read_result(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> ResultResponse:
    """
    Get a specific result by ID:
    - **result_id**: unique identifier of the result
    """
    result = result_crud.get(db, id=result_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Result not found"
        )
    return result


@router.put(
    "/{result_id}",
    response_model=ResultResponse,
    summary="Update result",
    description="Update result information (therapists only)"
)
def update_result(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    result_id: int,
    result_in: ResultUpdate
) -> ResultResponse:
    """
    Update result information:
    - **result_id**: unique identifier of the result
    - **activity_id**: new activity ID (optional)
    - **status**: new status (optional)
    - **strength**: new strength measurement (optional)
    - **duration_time**: new duration (optional)
    - **sensor_state**: new sensor data (optional)
    """
    result = result_crud.get(db, id=result_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Result not found"
        )

    # Verify new activity if provided
    if result_in.activity_id:
        activity = activity_crud.get(db, id=result_in.activity_id)
        if not activity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid activity ID"
            )

    result = result_crud.update(db, db_obj=result, obj_in=result_in)
    return result


@router.delete(
    "/{result_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete result",
    description="Delete a result by ID (therapists only)"
)
def delete_result(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    result_id: int
) -> None:
    """
    Delete a result:
    - **result_id**: unique identifier of the result to delete
    """
    result = result_crud.get(db, id=result_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Result not found"
        )

    result_crud.delete(db, id=result_id)


# ============= Step Results Endpoints =============

@router.post(
    "/with-steps",
    response_model=ResultWithStepsResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create result with step results",
    description="Create a complete execution result including all step results"
)
def create_result_with_steps(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    result_in: ResultWithStepsCreate
) -> ResultWithStepsResponse:
    """
    Create a complete result with step results for activity execution:
    - **activity_id**: ID of the executed activity
    - **status**: overall result status (success, partial, failed)
    - **step_results**: array of individual step results
    """
    # Verify activity exists
    activity = activity_crud.get(db, id=result_in.activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )

    # Create the main result first
    result_data = result_in.model_dump(exclude={'step_results'})
    db_result = Result(**result_data)
    db.add(db_result)
    db.commit()
    db.refresh(db_result)

    # Create step results if provided
    if result_in.step_results:
        from app.models.activity_step_result import ActivityStepResult
        for step_result in result_in.step_results:
            step_data = step_result.model_dump()
            step_data['result_id'] = db_result.id
            db_step = ActivityStepResult(**step_data)
            db.add(db_step)
        db.commit()

    # Update activity status to completed
    activity.status = 'completed'
    db.commit()
    db.refresh(activity)

    # Refresh to get step_results relationship
    db.refresh(db_result)

    return db_result


@router.get(
    "/{result_id}/with-steps",
    response_model=ResultWithStepsResponse,
    summary="Get result with step results",
    description="Retrieve a result including all its step results"
)
def read_result_with_steps(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> ResultWithStepsResponse:
    """
    Get a result with all its step results:
    - **result_id**: unique identifier of the result
    """
    result = result_crud.get(db, id=result_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Result not found"
        )
    return result


@router.get(
    "/{result_id}/steps",
    response_model=List[ActivityStepResultResponse],
    summary="Get step results",
    description="Retrieve all step results for a specific result"
)
def read_step_results(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> List[ActivityStepResultResponse]:
    """
    Get all step results for a result:
    - **result_id**: ID of the parent result
    """
    result = result_crud.get(db, id=result_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Result not found"
        )

    return activity_step_result_crud.get_by_result(db, result_id=result_id)


@router.put(
    "/steps/{step_result_id}",
    response_model=ActivityStepResultResponse,
    summary="Update step result",
    description="Update a specific step result"
)
def update_step_result(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    step_result_id: int,
    step_in: ActivityStepResultUpdate
) -> ActivityStepResultResponse:
    """
    Update a step result:
    - **step_result_id**: ID of the step result to update
    """
    step_result = activity_step_result_crud.get(db, id=step_result_id)
    if not step_result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Step result not found"
        )

    return activity_step_result_crud.update(db, db_obj=step_result, obj_in=step_in)
