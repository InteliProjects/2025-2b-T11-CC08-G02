from pydantic import BaseModel, Field, ConfigDict, field_serializer
from typing import Optional, List, Dict, Any
from datetime import datetime
import json


class ChatMessageBase(BaseModel):
    """Base chat message schema"""
    content: str = Field(..., description="Message content")
    role: str = Field(..., pattern="^(user|assistant|system)$", description="Message role")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")


class ChatMessageCreate(BaseModel):
    """Schema for creating a new chat message"""
    content: str = Field(..., description="Message content")
    mentioned_patients: Optional[List[int]] = Field(default=None, description="List of patient IDs mentioned in the message")


class ChatMessageResponse(ChatMessageBase):
    """Schema for chat message response"""
    id: int
    session_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    @classmethod
    def model_validate(cls, obj, **kwargs):
        """Custom validation to handle message_metadata to metadata conversion"""
        if hasattr(obj, 'message_metadata') and not hasattr(obj, 'metadata'):
            # Parse JSON string to dict
            if obj.message_metadata:
                try:
                    obj.metadata = json.loads(obj.message_metadata)
                except:
                    obj.metadata = {}
            else:
                obj.metadata = None
        return super().model_validate(obj, **kwargs)


class ChatSessionBase(BaseModel):
    """Base chat session schema"""
    title: str = Field(default="Nova Conversa", description="Session title")
    patient_id: Optional[int] = Field(None, description="Associated patient ID")


class ChatSessionCreate(ChatSessionBase):
    """Schema for creating a new chat session"""
    pass


class ChatSessionUpdate(BaseModel):
    """Schema for updating chat session"""
    title: Optional[str] = None
    status: Optional[str] = Field(None, pattern="^(active|completed|cancelled)$")
    patient_id: Optional[int] = None


class ChatSessionResponse(ChatSessionBase):
    """Schema for chat session response"""
    id: int
    therapist_id: int
    status: str
    activity_created: bool
    activity_id: Optional[int]
    created_at: datetime
    updated_at: datetime
    messages: List[ChatMessageResponse] = []

    model_config = ConfigDict(from_attributes=True)


class ChatSessionList(BaseModel):
    """Schema for paginated chat session list"""
    total: int
    sessions: List[ChatSessionResponse]


class ChatRequest(BaseModel):
    """Schema for chat interaction request"""
    message: str = Field(..., description="User message")
    session_id: Optional[int] = Field(None, description="Existing session ID, if continuing a conversation")
    mentioned_patients: Optional[List[int]] = Field(default=None, description="List of patient IDs mentioned with @")


class ChatResponse(BaseModel):
    """Schema for chat interaction response"""
    session_id: int
    message: ChatMessageResponse
    suggested_actions: Optional[List[str]] = Field(default=None, description="Suggested next actions for the user")
    activity_id: Optional[int] = Field(default=None, description="ID of created activity if applicable")


class ActivityGenerationRequest(BaseModel):
    """Schema for activity generation from chat"""
    session_id: int = Field(..., description="Chat session ID")
    modifications: Optional[str] = Field(None, description="Additional modifications requested by user")
    create_in_db: bool = Field(default=False, description="Whether to create activity in database")


class ActivityGenerationResponse(BaseModel):
    """Schema for generated activity response"""
    activity_name: str
    patient_id: int
    steps: List[Dict[str, Any]]
    generated_code: str
    activity_id: Optional[int] = Field(None, description="Created activity ID if create_in_db was True")
    message: str
