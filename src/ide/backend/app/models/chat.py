from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class ChatSession(Base):
    """Chat session model for activity creation assistance"""

    __tablename__ = "chat_sessions"

    id = Column(Integer, primary_key=True, index=True)
    therapist_id = Column(Integer, ForeignKey("users.id", name="therapist_chat_sessions"), nullable=False)
    patient_id = Column(Integer, ForeignKey("patients.id", name="patient_chat_sessions"), nullable=True)
    title = Column(String, nullable=False, default="Nova Conversa")
    status = Column(String, nullable=False, default="active")  # 'active', 'completed', 'cancelled'
    activity_created = Column(Boolean, default=False)  # Se uma atividade foi criada a partir desta sessão
    activity_id = Column(Integer, ForeignKey("activities.id", name="chat_session_activity"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    therapist = relationship("User", foreign_keys=[therapist_id])
    patient = relationship("Patient", foreign_keys=[patient_id])
    activity = relationship("Activity", foreign_keys=[activity_id])
    messages = relationship("ChatMessage", back_populates="session", cascade="all, delete-orphan", order_by="ChatMessage.created_at")


class ChatMessage(Base):
    """Chat message model"""

    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("chat_sessions.id", name="chat_session_messages"), nullable=False)
    role = Column(String, nullable=False)  # 'user', 'assistant', 'system'
    content = Column(Text, nullable=False)
    message_metadata = Column(Text)  # JSON string with additional metadata (mentioned patients, tool calls, etc.)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    session = relationship("ChatSession", back_populates="messages")

