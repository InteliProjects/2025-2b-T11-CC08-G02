from pydantic import BaseModel, Field, ConfigDict, AliasChoices
from typing import Optional
from datetime import datetime


class PatientBase(BaseModel):
    """Base patient schema"""

    model_config = ConfigDict(populate_by_name=True)

    username: str = Field(..., min_length=3, max_length=100, description="Patient full name")
    clinic: Optional[str] = Field(None, max_length=255, description="Clinic name")
    email: Optional[str] = Field(None, max_length=255, description="Patient email")
    phone: Optional[str] = Field(None, max_length=20, description="Patient phone number")
    gender: Optional[str] = Field(None, max_length=20, description="Patient gender")
    dominant_hand: Optional[str] = Field(
        None,
        max_length=20,
        description="Patient dominant hand",
        validation_alias=AliasChoices("dominantHand", "dominant_hand"),
        serialization_alias="dominantHand"
    )
    notes: Optional[str] = Field(None, max_length=1000, description="Patient notes")
    address: Optional[str] = Field(None, max_length=1000, description="Patient address")
    referral_source: Optional[str] = Field(
        None,
        max_length=255,
        description="Referral source",
        validation_alias=AliasChoices("referralSource", "referral_source"),
        serialization_alias="referralSource"
    )


class PatientCreate(PatientBase):
    """Schema for creating a new patient"""
    pass


class PatientUpdate(BaseModel):
    """Schema for updating patient information"""
    model_config = ConfigDict(populate_by_name=True)

    username: Optional[str] = Field(None, min_length=3, max_length=100)
    clinic: Optional[str] = Field(None, max_length=255)
    email: Optional[str] = Field(None, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    gender: Optional[str] = Field(None, max_length=20)
    dominant_hand: Optional[str] = Field(
        None,
        max_length=20,
        validation_alias=AliasChoices("dominantHand", "dominant_hand"),
        serialization_alias="dominantHand"
    )
    notes: Optional[str] = Field(None, max_length=1000)
    address: Optional[str] = Field(None, max_length=1000)
    referral_source: Optional[str] = Field(
        None,
        max_length=255,
        validation_alias=AliasChoices("referralSource", "referral_source"),
        serialization_alias="referralSource"
    )


class PatientResponse(PatientBase):
    """Schema for patient response"""
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class PatientList(BaseModel):
    """Schema for paginated patient list"""
    total: int
    patients: list[PatientResponse]
