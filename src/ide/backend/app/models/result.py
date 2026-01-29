from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class Result(Base):
    """Result model for activity outcomes"""

    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id", name="result_activity"), nullable=False)
    status = Column(String, nullable=False)  # 'success', 'partial', 'failed'
    strength = Column(String)  # Strength measurement (e.g., 'weak', 'moderate', 'strong')
    duration_time = Column(DateTime(timezone=True))  # Duration of the activity
    sensor_state = Column(Text)  # JSON string with sensor data from FSR sensors
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Additional fields for execution tracking
    total_steps = Column(Integer, nullable=True)  # Total number of steps in the activity
    completed_steps = Column(Integer, nullable=True)  # Number of completed steps
    success_steps = Column(Integer, nullable=True)  # Number of successful steps
    partial_steps = Column(Integer, nullable=True)  # Number of partial steps
    failed_steps = Column(Integer, nullable=True)  # Number of failed steps
    total_duration_seconds = Column(Float, nullable=True)  # Total duration in seconds
    avg_force = Column(Float, nullable=True)  # Average force across all steps
    max_force = Column(Float, nullable=True)  # Maximum force across all steps

    # Relationships
    activity = relationship("Activity", back_populates="results")
    step_results = relationship("ActivityStepResult", back_populates="result", cascade="all, delete-orphan")
