from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class ActivityStepResult(Base):
    """Model for storing individual step results during activity execution"""

    __tablename__ = "activity_step_results"

    id = Column(Integer, primary_key=True, index=True)
    result_id = Column(Integer, ForeignKey("results.id", name="step_result_result"), nullable=False)
    step_index = Column(Integer, nullable=False)  # Order of the step in the activity
    step_type = Column(String, nullable=False)  # 'grip', 'hold', 'release'
    status = Column(String, nullable=False, default='pending')  # 'pending', 'completed', 'partial', 'failed'

    # Step-specific data
    grip_type = Column(String, nullable=True)  # For grip steps: 'pinch', 'power', 'lateral', etc.
    target_duration = Column(Float, nullable=True)  # For hold steps: target duration in seconds
    actual_duration = Column(Float, nullable=True)  # Actual duration achieved

    # Sensor data at the moment of validation
    sensor_data = Column(JSON, nullable=True)  # {thumb: 0, index: 0, middle: 0, ring: 0, pinky: 0}
    max_force = Column(Float, nullable=True)  # Maximum force recorded during the step
    avg_force = Column(Float, nullable=True)  # Average force during the step

    # Validation thresholds
    force_threshold = Column(Float, nullable=True)  # Minimum force required for validation
    force_achieved = Column(Float, nullable=True)  # Force achieved at validation

    # Timestamps
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    result = relationship("Result", back_populates="step_results")
