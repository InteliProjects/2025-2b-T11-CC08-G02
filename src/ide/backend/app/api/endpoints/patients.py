from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.crud import patient_crud
from app.schemas.patient import PatientCreate, PatientUpdate, PatientResponse, PatientList
from app.core.deps import get_current_user, get_current_therapist
from app.models.user import User
from config.database import get_db

router = APIRouter()


@router.post(
    "/",
    response_model=PatientResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new patient",
    description="Create a new patient record (therapists only)"
)
def create_patient(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    patient_in: PatientCreate
) -> PatientResponse:
    """
    Create a new patient with the following information:
    - **username**: unique username
    - **clinic**: clinic name (optional)
    - **email**: patient contact email
    - **phone**: patient phone number
    - **gender**: gender identity
    - **dominantHand**: dominant hand (right, left, ambidextrous)
    - **notes**: additional observations
    - **address**: patient address
    - **referralSource**: who referred/indicated the patient
    """
    # Check if username already exists
    patient = patient_crud.get_by_username(db, username=patient_in.username)
    if patient:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Patient username already registered"
        )

    patient = patient_crud.create(db, obj_in=patient_in)
    return patient


@router.get(
    "/",
    response_model=PatientList,
    summary="Get all patients",
    description="Retrieve a paginated list of all patients"
)
def read_patients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of records to return")
) -> PatientList:
    """
    Retrieve all patients with pagination:
    - **skip**: number of records to skip (default: 0)
    - **limit**: maximum number of records to return (default: 100)
    """
    patients = patient_crud.get_multi(db, skip=skip, limit=limit)
    total = patient_crud.get_count(db)
    return PatientList(total=total, patients=patients)


@router.get(
    "/clinic/{clinic}",
    response_model=List[PatientResponse],
    summary="Get patients by clinic",
    description="Retrieve all patients from a specific clinic"
)
def read_patients_by_clinic(
    clinic: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[PatientResponse]:
    """
    Retrieve patients by clinic:
    - **clinic**: clinic name
    """
    patients = patient_crud.get_by_clinic(db, clinic=clinic, skip=skip, limit=limit)
    return patients


@router.get(
    "/{patient_id}",
    response_model=PatientResponse,
    summary="Get patient by ID",
    description="Retrieve a specific patient by their ID"
)
def read_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> PatientResponse:
    """
    Get a specific patient by ID:
    - **patient_id**: unique identifier of the patient
    """
    patient = patient_crud.get(db, id=patient_id)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    return patient


@router.put(
    "/{patient_id}",
    response_model=PatientResponse,
    summary="Update patient",
    description="Update patient information (therapists only)"
)
def update_patient(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    patient_id: int,
    patient_in: PatientUpdate
) -> PatientResponse:
    """
    Update patient information:
    - **patient_id**: unique identifier of the patient
    - **username**: new username (optional)
    - **clinic**: new clinic (optional)
    - **email**: patient contact email
    - **phone**: patient phone number
    - **gender**: gender identity
    - **dominantHand**: dominant hand (right, left, ambidextrous)
    - **notes**: additional observations
    - **address**: patient address
    - **referralSource**: who referred/indicated the patient
    """
    patient = patient_crud.get(db, id=patient_id)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )

    # Check if new username is already taken
    if patient_in.username and patient_in.username != patient.username:
        existing_patient = patient_crud.get_by_username(db, username=patient_in.username)
        if existing_patient:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered"
            )

    patient = patient_crud.update(db, db_obj=patient, obj_in=patient_in)
    return patient


@router.delete(
    "/{patient_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete patient",
    description="Delete a patient by ID (therapists only)"
)
def delete_patient(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    patient_id: int
) -> None:
    """
    Delete a patient:
    - **patient_id**: unique identifier of the patient to delete
    """
    patient = patient_crud.get(db, id=patient_id)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )

    patient_crud.delete(db, id=patient_id)
