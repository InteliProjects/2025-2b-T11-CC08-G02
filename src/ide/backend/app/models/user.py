from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class User(Base):
    """User model for authentication"""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    role = Column(Integer, nullable=False)  # 1 = therapist, 2 = patient
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    therapist_activities = relationship(
        "Activity",
        foreign_keys="Activity.therapist_id",
        back_populates="therapist",
        cascade="all, delete-orphan"
    )
