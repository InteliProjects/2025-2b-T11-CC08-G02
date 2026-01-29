from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class ResultBase(BaseModel):
    """Base result schema"""
    activity_id: int = Field(..., gt=0, description="ID of the associated activity")
    status: str = Field(
        ...,
        pattern="^(success|partial|failed)$",
        description="Result status"
    )
    strength: Optional[str] = Field(None, description="Strength measurement (weak, moderate, strong)")
    duration_time: Optional[datetime] = Field(None, description="Duration of the activity")
    sensor_state: Optional[str] = Field(None, description="JSON string with FSR sensor data")


class ResultCreate(ResultBase):
    """Schema for creating a new result"""
    pass


class ResultUpdate(BaseModel):
    """Schema for updating result information"""
    activity_id: Optional[int] = Field(None, gt=0)
    status: Optional[str] = Field(None, pattern="^(success|partial|failed)$")
    strength: Optional[str] = None
    duration_time: Optional[datetime] = None
    sensor_state: Optional[str] = None


class ResultResponse(ResultBase):
    """Schema for result response"""
    id: int
    created_at: datetime
    # Step count fields
    total_steps: Optional[int] = None
    completed_steps: Optional[int] = None
    success_steps: Optional[int] = None
    partial_steps: Optional[int] = None
    failed_steps: Optional[int] = None
    total_duration_seconds: Optional[float] = None
    avg_force: Optional[float] = None
    max_force: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)


class ResultList(BaseModel):
    """Schema for paginated result list"""
    total: int
    results: list[ResultResponse]
