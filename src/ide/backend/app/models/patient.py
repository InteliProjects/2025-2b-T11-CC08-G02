from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class Patient(Base):
    """Patient model with clinical information"""

    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, nullable=False, index=True)
    clinic = Column(String(255))
    email = Column(String(255), nullable=False, index=True, server_default="")
    phone = Column(String(20), nullable=False, server_default="")
    gender = Column(String(20), nullable=False, server_default="other")
    dominant_hand = Column(String(20), nullable=False, server_default="unknown")
    notes = Column(Text, nullable=False, server_default="")
    address = Column(Text, nullable=False, server_default="")
    referral_source = Column(String(255), nullable=False, server_default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    activities = relationship(
        "Activity",
        foreign_keys="Activity.patient_id",
        back_populates="patient",
        cascade="all, delete-orphan"
    )
