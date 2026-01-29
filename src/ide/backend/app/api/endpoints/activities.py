from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.crud import activity_crud, user_crud, patient_crud
from app.schemas.activity import ActivityCreate, ActivityUpdate, ActivityResponse, ActivityList
from app.core.deps import get_current_user, get_current_therapist
from app.models.user import User
from app.services.phy_code_generator import get_phy_code_generator
from config.database import get_db
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post(
    "/",
    response_model=ActivityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new activity",
    description="Create a new therapeutic activity for a patient (therapists only)"
)
def create_activity(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    activity_in: ActivityCreate
) -> ActivityResponse:
    """
    Create a new activity with the following information:
    - **patient_id**: ID of the patient
    - **therapist_id**: ID of the therapist
    - **type**: type of therapeutic activity
    - **status**: activity status (pending, in_progress, completed, cancelled)
    - **grip**: type of grip used (optional)
    - **date**: date and time of the activity
    - **source_code**: Physio Lang source code (auto-generated if not provided)
    """
    # Verify patient exists
    patient = patient_crud.get(db, id=activity_in.patient_id)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )

    # Verify therapist exists
    therapist = user_crud.get(db, id=activity_in.therapist_id)
    if not therapist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Therapist not found"
        )
    if therapist.role != 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User is not a therapist"
        )

    # Generate Physio Lang source code if not provided
    if not activity_in.source_code:
        try:
            logger.info(f"Generating Physio Lang code for activity: {activity_in.type}")
            code_generator = get_phy_code_generator()
            
            # Extract steps from source_code if it contains JSON, otherwise create basic steps
            steps = []
            if hasattr(activity_in, 'steps') and activity_in.steps:
                steps = activity_in.steps
            else:
                # Create default steps based on activity type and grip
                if activity_in.grip:
                    steps = [
                        {"type": "grip", "gripType": activity_in.grip},
                        {"type": "hold", "duration": 5},
                        {"type": "release"}
                    ]
            
            activity_in.source_code = code_generator.generate_from_activity(
                activity_name=activity_in.type,
                patient_name=patient.full_name if hasattr(patient, 'full_name') else patient.username,
                steps=steps,
                activity_type=activity_in.type
            )
            logger.info("Physio Lang code generated successfully")
            
        except Exception as e:
            logger.error(f"Error generating Physio Lang code: {e}")
            # Continue without source code - it's optional
            activity_in.source_code = None

    activity = activity_crud.create(db, obj_in=activity_in)
    return activity


@router.get(
    "/",
    response_model=ActivityList,
    summary="Get all activities",
    description="Retrieve a paginated list of all activities (authenticated users)"
)
def read_activities(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of records to return")
) -> ActivityList:
    """
    Retrieve all activities with pagination:
    - **skip**: number of records to skip (default: 0)
    - **limit**: maximum number of records to return (default: 100)
    """
    activities = activity_crud.get_multi(db, skip=skip, limit=limit)
    total = activity_crud.get_count(db)
    
    # Enrich activities with patient and therapist objects
    enriched_activities = []
    for activity in activities:
        response_dict = {
            **activity.__dict__,
            "patient": activity.patient,
            "therapist": activity.therapist
        }
        enriched_activities.append(ActivityResponse(**response_dict))
    
    return ActivityList(total=total, activities=enriched_activities)


@router.get(
    "/patient/{patient_id}",
    response_model=List[ActivityResponse],
    summary="Get activities by patient",
    description="Retrieve all activities for a specific patient (authenticated users)"
)
def read_activities_by_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[ActivityResponse]:
    """
    Retrieve activities for a specific patient:
    - **patient_id**: ID of the patient
    """
    activities = activity_crud.get_by_patient(db, patient_id=patient_id, skip=skip, limit=limit)
    return activities


@router.get(
    "/therapist/{therapist_id}",
    response_model=List[ActivityResponse],
    summary="Get activities by therapist",
    description="Retrieve all activities for a specific therapist (authenticated users)"
)
def read_activities_by_therapist(
    therapist_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[ActivityResponse]:
    """
    Retrieve activities for a specific therapist:
    - **therapist_id**: ID of the therapist
    """
    activities = activity_crud.get_by_therapist(db, therapist_id=therapist_id, skip=skip, limit=limit)
    return activities


@router.get(
    "/status/{status}",
    response_model=List[ActivityResponse],
    summary="Get activities by status",
    description="Retrieve all activities with a specific status (authenticated users)"
)
def read_activities_by_status(
    status: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[ActivityResponse]:
    """
    Retrieve activities by status:
    - **status**: activity status (pending, in_progress, completed, cancelled)
    """
    valid_statuses = ["pending", "in_progress", "completed", "cancelled"]
    if status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Status must be one of: {', '.join(valid_statuses)}"
        )

    activities = activity_crud.get_by_status(db, status=status, skip=skip, limit=limit)
    return activities


@router.get(
    "/{activity_id}",
    response_model=ActivityResponse,
    summary="Get activity by ID",
    description="Retrieve a specific activity by its ID (authenticated users)"
)
def read_activity(
    activity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> ActivityResponse:
    """
    Retrieve a specific activity by ID:
    - **activity_id**: ID of the activity
    """
    activity = activity_crud.get(db, id=activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )
    
    # Enrich with patient and therapist objects
    response_dict = {
        **activity.__dict__,
        "patient": activity.patient,
        "therapist": activity.therapist
    }
    
    return ActivityResponse(**response_dict)
    """
    Get a specific activity by ID:
    - **activity_id**: unique identifier of the activity
    """
    activity = activity_crud.get(db, id=activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )
    return activity


@router.put(
    "/{activity_id}",
    response_model=ActivityResponse,
    summary="Update activity",
    description="Update activity information (therapists only)"
)
def update_activity(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    activity_id: int,
    activity_in: ActivityUpdate
) -> ActivityResponse:
    """
    Update activity information:
    - **activity_id**: unique identifier of the activity
    - **patient_id**: new patient ID (optional)
    - **therapist_id**: new therapist ID (optional)
    - **type**: new activity type (optional)
    - **status**: new status (optional)
    - **grip**: new grip type (optional)
    - **date**: new date (optional)
    """
    activity = activity_crud.get(db, id=activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )

    # Verify new patient if provided
    if activity_in.patient_id:
        patient = patient_crud.get(db, id=activity_in.patient_id)
        if not patient:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid patient ID"
            )

    # Verify new therapist if provided
    if activity_in.therapist_id:
        therapist = user_crud.get(db, id=activity_in.therapist_id)
        if not therapist or therapist.role != 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid therapist ID"
            )

    activity = activity_crud.update(db, db_obj=activity, obj_in=activity_in)
    
    # Enrich with patient and therapist objects
    response_dict = {
        **activity.__dict__,
        "patient": activity.patient,
        "therapist": activity.therapist
    }
    
    return ActivityResponse(**response_dict)


@router.delete(
    "/{activity_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete activity",
    description="Delete an activity by ID (therapists only)"
)
def delete_activity(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    activity_id: int
) -> None:
    """
    Delete an activity:
    - **activity_id**: unique identifier of the activity to delete
    """
    activity = activity_crud.get(db, id=activity_id)
    if not activity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity not found"
        )

    activity_crud.delete(db, id=activity_id)
