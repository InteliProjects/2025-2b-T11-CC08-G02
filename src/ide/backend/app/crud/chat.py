from typing import List, Optional
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.chat import ChatSession, ChatMessage
from app.schemas.chat import ChatSessionCreate, ChatSessionUpdate, ChatMessageCreate


class CRUDChatSession(CRUDBase[ChatSession, ChatSessionCreate, ChatSessionUpdate]):
    """CRUD operations for ChatSession model"""

    def get_by_therapist(
        self, db: Session, *, therapist_id: int, skip: int = 0, limit: int = 100
    ) -> List[ChatSession]:
        """Get chat sessions by therapist ID"""
        return (
            db.query(ChatSession)
            .filter(ChatSession.therapist_id == therapist_id)
            .order_by(ChatSession.updated_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_active_sessions(
        self, db: Session, *, therapist_id: int, skip: int = 0, limit: int = 100
    ) -> List[ChatSession]:
        """Get active chat sessions by therapist ID"""
        return (
            db.query(ChatSession)
            .filter(
                ChatSession.therapist_id == therapist_id,
                ChatSession.status == "active"
            )
            .order_by(ChatSession.updated_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_with_therapist(
        self, db: Session, *, obj_in: ChatSessionCreate, therapist_id: int
    ) -> ChatSession:
        """Create a new chat session for a therapist"""
        db_obj = ChatSession(
            therapist_id=therapist_id,
            title=obj_in.title,
            patient_id=obj_in.patient_id,
            status="active"
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def mark_as_completed(
        self, db: Session, *, session_id: int, activity_id: Optional[int] = None
    ) -> Optional[ChatSession]:
        """Mark a chat session as completed"""
        db_obj = db.query(ChatSession).filter(ChatSession.id == session_id).first()
        if db_obj:
            db_obj.status = "completed"
            db_obj.activity_created = True if activity_id else False
            if activity_id:
                db_obj.activity_id = activity_id
            db.commit()
            db.refresh(db_obj)
        return db_obj


class CRUDChatMessage(CRUDBase[ChatMessage, ChatMessageCreate, ChatMessageCreate]):
    """CRUD operations for ChatMessage model"""

    def get_by_session(
        self, db: Session, *, session_id: int, skip: int = 0, limit: int = 100
    ) -> List[ChatMessage]:
        """Get messages by session ID"""
        return (
            db.query(ChatMessage)
            .filter(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_message(
        self, db: Session, *, session_id: int, role: str, content: str, message_metadata: Optional[str] = None
    ) -> ChatMessage:
        """Create a new message in a session"""
        db_obj = ChatMessage(
            session_id=session_id,
            role=role,
            content=content,
            message_metadata=message_metadata
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_conversation_history(
        self, db: Session, *, session_id: int, limit: int = 100
    ) -> List[dict]:
        """Get conversation history formatted for AI context (last N messages)"""
        import json
        
        # Get last N messages (ordered by date desc, then reversed)
        messages = (
            db.query(ChatMessage)
            .filter(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
            .all()
        )
        
        # Reverse to get chronological order
        messages = list(reversed(messages))
        
        history = []
        for msg in messages:
            msg_dict = {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.created_at.isoformat() if msg.created_at else None
            }
            # Include metadata if available
            if msg.message_metadata:
                try:
                    msg_dict["metadata"] = json.loads(msg.message_metadata)
                except (json.JSONDecodeError, TypeError):
                    msg_dict["metadata"] = {}
            history.append(msg_dict)
        return history


chat_session_crud = CRUDChatSession(ChatSession)
chat_message_crud = CRUDChatMessage(ChatMessage)
