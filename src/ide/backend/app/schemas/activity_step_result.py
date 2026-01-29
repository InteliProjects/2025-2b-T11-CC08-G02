from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Dict, Any, List
from datetime import datetime


class SensorDataSchema(BaseModel):
    """Schema for sensor data"""
    thumb: float = 0
    index: float = 0
    middle: float = 0
    ring: float = 0
    pinky: float = 0


class ActivityStepResultBase(BaseModel):
    """Base schema for activity step results"""
    step_index: int = Field(..., ge=0, description="Index of the step in the activity")
    step_type: str = Field(..., pattern="^(grip|hold|release|free_movement)$", description="Type of step")
    status: str = Field(
        default='pending',
        pattern="^(pending|completed|partial|failed)$",
        description="Status of the step execution"
    )

    # Step-specific data
    grip_type: Optional[str] = Field(None, description="Grip type for grip steps")
    target_duration: Optional[float] = Field(None, ge=0, description="Target duration for hold steps")
    actual_duration: Optional[float] = Field(None, ge=0, description="Actual duration achieved")

    # Sensor data
    sensor_data: Optional[Dict[str, float]] = Field(None, description="Sensor readings at validation")
    max_force: Optional[float] = Field(None, ge=0, description="Maximum force recorded")
    avg_force: Optional[float] = Field(None, ge=0, description="Average force recorded")

    # Validation
    force_threshold: Optional[float] = Field(None, ge=0, description="Force threshold for validation")
    force_achieved: Optional[float] = Field(None, ge=0, description="Force achieved at validation")

    # Timestamps
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class ActivityStepResultCreate(BaseModel):
    """Schema for creating a step result"""
    result_id: int = Field(..., gt=0, description="ID of the parent result")
    step_index: int = Field(..., ge=0)
    step_type: str = Field(..., pattern="^(grip|hold|release|free_movement)$")
    status: str = Field(default='pending', pattern="^(pending|completed|partial|failed)$")
    grip_type: Optional[str] = None
    target_duration: Optional[float] = None
    actual_duration: Optional[float] = None
    sensor_data: Optional[Dict[str, float]] = None
    max_force: Optional[float] = None
    avg_force: Optional[float] = None
    force_threshold: Optional[float] = None
    force_achieved: Optional[float] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class StepResultInput(BaseModel):
    """Schema for step result input within ResultWithStepsCreate (no result_id required)"""
    step_index: int = Field(..., ge=0)
    step_type: str = Field(..., pattern="^(grip|hold|release|free_movement)$")
    status: str = Field(default='pending', pattern="^(pending|completed|partial|failed)$")
    grip_type: Optional[str] = None
    target_duration: Optional[float] = None
    actual_duration: Optional[float] = None
    sensor_data: Optional[Dict[str, float]] = None
    max_force: Optional[float] = None
    avg_force: Optional[float] = None
    force_threshold: Optional[float] = None
    force_achieved: Optional[float] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class ActivityStepResultUpdate(BaseModel):
    """Schema for updating a step result"""
    status: Optional[str] = Field(None, pattern="^(pending|completed|partial|failed)$")
    actual_duration: Optional[float] = None
    sensor_data: Optional[Dict[str, float]] = None
    max_force: Optional[float] = None
    avg_force: Optional[float] = None
    force_achieved: Optional[float] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class ActivityStepResultResponse(ActivityStepResultBase):
    """Schema for step result response"""
    id: int
    result_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class ActivityStepResultList(BaseModel):
    """Schema for list of step results"""
    total: int
    step_results: List[ActivityStepResultResponse]


# Extended Result schemas with step results

class ResultWithStepsCreate(BaseModel):
    """Schema for creating a result with step results"""
    activity_id: int = Field(..., gt=0, description="ID of the activity")
    status: str = Field(..., pattern="^(success|partial|failed)$")
    strength: Optional[str] = Field(None, pattern="^(weak|moderate|strong)$")
    duration_time: Optional[datetime] = None
    sensor_state: Optional[str] = None
    total_steps: Optional[int] = None
    completed_steps: Optional[int] = None
    success_steps: Optional[int] = None
    partial_steps: Optional[int] = None
    failed_steps: Optional[int] = None
    total_duration_seconds: Optional[float] = None
    avg_force: Optional[float] = None
    max_force: Optional[float] = None
    step_results: Optional[List[StepResultInput]] = None


class ResultWithStepsResponse(BaseModel):
    """Schema for result response with step results"""
    id: int
    activity_id: int
    status: str
    strength: Optional[str] = None
    duration_time: Optional[datetime] = None
    sensor_state: Optional[str] = None
    total_steps: Optional[int] = None
    completed_steps: Optional[int] = None
    success_steps: Optional[int] = None
    partial_steps: Optional[int] = None
    failed_steps: Optional[int] = None
    total_duration_seconds: Optional[float] = None
    avg_force: Optional[float] = None
    max_force: Optional[float] = None
    created_at: datetime
    step_results: List[ActivityStepResultResponse] = []

    model_config = ConfigDict(from_attributes=True)
