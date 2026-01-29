from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime


class SimplePatient(BaseModel):
    """Simplified patient schema for activity response"""
    id: int
    username: str
    clinic: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)


class SimpleUser(BaseModel):
    """Simplified user schema for activity response"""
    id: int
    username: str
    role: int
    
    model_config = ConfigDict(from_attributes=True)


class ActivityStepData(BaseModel):
    """Schema for activity step data"""
    step_order: int
    step_type: str
    step_data: Optional[Dict[str, Any]] = None
    status: str = "pending"


class ActivityBase(BaseModel):
    """Base activity schema"""
    patient_id: int = Field(..., gt=0, description="ID of the patient")
    therapist_id: int = Field(..., gt=0, description="ID of the therapist")
    type: str = Field(..., description="Type of therapeutic activity")
    status: str = Field(
        ...,
        pattern="^(pending|in_progress|completed|cancelled)$",
        description="Activity status"
    )
    grip: Optional[str] = Field(None, description="Type of grip used (pinch, power, lateral, etc.)")
    date: datetime = Field(..., description="Date and time of the activity")
    source_code: Optional[str] = Field(None, description="Physio Lang source code for the activity")
    javascript_code: Optional[str] = Field(None, description="Generated JavaScript code from compilation")
    steps: Optional[List[Dict[str, Any]]] = Field(None, description="JSON array of activity steps")


class ActivityCreate(ActivityBase):
    """Schema for creating a new activity"""
    pass


class ActivityUpdate(BaseModel):
    """Schema for updating activity information"""
    patient_id: Optional[int] = Field(None, gt=0)
    therapist_id: Optional[int] = Field(None, gt=0)
    type: Optional[str] = None
    status: Optional[str] = Field(None, pattern="^(pending|in_progress|completed|cancelled)$")
    grip: Optional[str] = None
    date: Optional[datetime] = None
    source_code: Optional[str] = None
    javascript_code: Optional[str] = None
    steps: Optional[List[Dict[str, Any]]] = None


class ActivityResponse(ActivityBase):
    """Schema for activity response"""
    id: int
    created_at: datetime
    patient: Optional[SimplePatient] = None
    therapist: Optional[SimpleUser] = None

    model_config = ConfigDict(from_attributes=True)


class ActivityList(BaseModel):
    """Schema for paginated activity list"""
    total: int
    activities: list[ActivityResponse]
