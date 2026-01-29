from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    username: str = Field(..., min_length=3, max_length=50, description="Username for authentication")
    role: int = Field(..., ge=1, le=2, description="User role: 1 = therapist, 2 = patient")


class UserCreate(UserBase):
    """Schema for creating a new user"""
    password: str = Field(..., min_length=6, description="User password (min 6 characters)")


class UserUpdate(BaseModel):
    """Schema for updating user information"""
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    password: Optional[str] = Field(None, min_length=6)
    role: Optional[int] = Field(None, ge=1, le=2)


class UserResponse(UserBase):
    """Schema for user response"""
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserList(BaseModel):
    """Schema for paginated user list"""
    total: int
    users: list[UserResponse]


# Auth Schemas
class UserLogin(BaseModel):
    """Schema for user login"""
    username: str = Field(..., description="Username")
    password: str = Field(..., description="Password")


class Token(BaseModel):
    """Schema for JWT token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token data"""
    user_id: Optional[int] = None
