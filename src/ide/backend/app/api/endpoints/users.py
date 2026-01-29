from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.crud import user_crud
from app.schemas.user import UserUpdate, UserResponse, UserList
from app.core.deps import get_current_user, get_current_therapist
from app.models.user import User
from config.database import get_db

router = APIRouter()


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user",
    description="Get information about the currently authenticated user"
)
def read_current_user(
    current_user: User = Depends(get_current_user)
) -> UserResponse:
    """
    Get current authenticated user information
    """
    return current_user


@router.get(
    "/",
    response_model=UserList,
    summary="Get all users",
    description="Retrieve a paginated list of all users (therapists only)"
)
def read_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of records to return")
) -> UserList:
    """
    Retrieve all users with pagination:
    - **skip**: number of records to skip (default: 0)
    - **limit**: maximum number of records to return (default: 100)
    """
    users = user_crud.get_multi(db, skip=skip, limit=limit)
    total = user_crud.get_count(db)
    return UserList(total=total, users=users)


@router.get(
    "/role/{role}",
    response_model=List[UserResponse],
    summary="Get users by role",
    description="Retrieve all users with a specific role (therapists only)"
)
def read_users_by_role(
    role: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100)
) -> List[UserResponse]:
    """
    Retrieve users by role:
    - **role**: user role (1 = therapist, 2 = patient)
    """
    if role not in [1, 2]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role must be 1 (therapist) or 2 (patient)"
        )

    users = user_crud.get_by_role(db, role=role, skip=skip, limit=limit)
    return users


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID",
    description="Retrieve a specific user by their ID (therapists only)"
)
def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist)
) -> UserResponse:
    """
    Get a specific user by ID:
    - **user_id**: unique identifier of the user
    """
    user = user_crud.get(db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user",
    description="Update user information (therapists only)"
)
def update_user(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    user_id: int,
    user_in: UserUpdate
) -> UserResponse:
    """
    Update user information:
    - **user_id**: unique identifier of the user
    - **username**: new username (optional)
    - **password**: new password (optional)
    - **role**: new role (optional)
    """
    user = user_crud.get(db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Check if new username is already taken
    if user_in.username and user_in.username != user.username:
        existing_user = user_crud.get_by_username(db, username=user_in.username)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already registered"
            )

    user = user_crud.update(db, db_obj=user, obj_in=user_in)
    return user


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user",
    description="Delete a user by ID (therapists only)"
)
def delete_user(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_therapist),
    user_id: int
) -> None:
    """
    Delete a user:
    - **user_id**: unique identifier of the user to delete
    """
    user = user_crud.get(db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    user_crud.delete(db, id=user_id)
