from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class Activity(Base):
    """Activity model for therapeutic activities"""

    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id", name="patient_activities"), nullable=False)
    therapist_id = Column(Integer, ForeignKey("users.id", name="therapist_activities"), nullable=False)
    type = Column(String, nullable=False)  # Type of activity (e.g., 'grip_strength', 'flexibility')
    status = Column(String, nullable=False)  # 'pending', 'in_progress', 'completed', 'cancelled'
    grip = Column(String)  # Type of grip used (e.g., 'pinch', 'power', 'lateral')
    date = Column(DateTime(timezone=True), nullable=False)
    source_code = Column(Text, nullable=True)  # Physio Lang source code for the activity
    javascript_code = Column(Text, nullable=True)  # Generated JavaScript code from compilation
    steps = Column(JSON, nullable=True)  # JSON array storing all activity steps with their data and status
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    patient = relationship("Patient", foreign_keys=[patient_id], back_populates="activities")
    therapist = relationship("User", foreign_keys=[therapist_id], back_populates="therapist_activities")
    results = relationship("Result", back_populates="activity", cascade="all, delete-orphan")
