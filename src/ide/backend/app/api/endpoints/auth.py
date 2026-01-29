from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud import user_crud
from app.schemas.user import UserCreate, UserLogin, Token, UserResponse
from app.core.security import create_access_token
from config.database import get_db
from config.settings import settings

router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Register a new user (therapist or patient) in the system"
)
def register(
    *,
    db: Session = Depends(get_db),
    user_in: UserCreate
) -> UserResponse:
    """
    Register a new user with the following information:
    - **username**: unique username for authentication
    - **password**: password for authentication (will be hashed)
    - **role**: user role (1 = therapist, 2 = patient)
    """
    # Check if username already exists
    user = user_crud.get_by_username(db, username=user_in.username)
    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )

    user = user_crud.create(db, obj_in=user_in)
    return user


@router.post(
    "/login",
    response_model=Token,
    summary="Login",
    description="Authenticate user and receive JWT access token"
)
def login(
    *,
    db: Session = Depends(get_db),
    user_in: UserLogin
) -> Token:
    """
    Login with username and password to receive an access token:
    - **username**: your username
    - **password**: your password

    Returns a JWT access token that should be included in the Authorization header
    for all subsequent requests as: `Authorization: Bearer <token>`
    """
    user = user_crud.authenticate(
        db,
        username=user_in.username,
        password=user_in.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)},
        expires_delta=access_token_expires
    )

    return Token(access_token=access_token, token_type="bearer")
