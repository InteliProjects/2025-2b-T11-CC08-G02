"""
Chat endpoints for activity creation assistant
Provides conversational AI interface for creating rehabilitation activities
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
import json
import traceback
import logging

# Configure logging
logger = logging.getLogger(__name__)

from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.chat import (
    ChatSessionCreate,
    ChatSessionUpdate,
    ChatSessionResponse,
    ChatSessionList,
    ChatMessageResponse,
    ChatRequest,
    ChatResponse,
    ActivityGenerationRequest,
    ActivityGenerationResponse,
)
from app.crud.chat import chat_session_crud, chat_message_crud
from app.crud.patient import patient_crud
from app.crud.activity import activity_crud
from app.services.agents import ActivityCreationAssistant
from app.services.activity_generator import generate_activity_from_draft
from app.services.phy_code_generator import get_phy_code_generator
from datetime import datetime as dt


def convert_message_to_response(message_orm) -> ChatMessageResponse:
    """Convert ORM ChatMessage to ChatMessageResponse schema"""
    message_metadata_dict = None
    if message_orm.message_metadata:
        try:
            message_metadata_dict = json.loads(message_orm.message_metadata)
        except:
            message_metadata_dict = {}
    
    return ChatMessageResponse(
        id=message_orm.id,
        session_id=message_orm.session_id,
        role=message_orm.role,
        content=message_orm.content,
        metadata=message_metadata_dict,
        created_at=message_orm.created_at
    )


def convert_session_to_response(session_orm) -> ChatSessionResponse:
    """Convert ORM ChatSession to ChatSessionResponse schema"""
    messages_response = [convert_message_to_response(msg) for msg in session_orm.messages]
    
    return ChatSessionResponse(
        id=session_orm.id,
        therapist_id=session_orm.therapist_id,
        title=session_orm.title,
        patient_id=session_orm.patient_id,
        status=session_orm.status,
        activity_created=session_orm.activity_created,
        activity_id=session_orm.activity_id,
        created_at=session_orm.created_at,
        updated_at=session_orm.updated_at,
        messages=messages_response
    )


router = APIRouter()


@router.post("/sessions", response_model=ChatSessionResponse, status_code=status.HTTP_201_CREATED)
def create_chat_session(
    session_in: ChatSessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Create a new chat session for activity creation
    """
    # Verify patient exists if specified
    if session_in.patient_id:
        patient = patient_crud.get(db, id=session_in.patient_id)
        if not patient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Patient with id {session_in.patient_id} not found"
            )
    
    session = chat_session_crud.create_with_therapist(
        db, obj_in=session_in, therapist_id=current_user.id
    )
    
    # Convert ORM model to Pydantic schema
    return convert_session_to_response(session)


@router.get("/sessions", response_model=ChatSessionList)
def list_chat_sessions(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    List chat sessions for current therapist
    """
    if active_only:
        sessions_orm = chat_session_crud.get_active_sessions(
            db, therapist_id=current_user.id, skip=skip, limit=limit
        )
    else:
        sessions_orm = chat_session_crud.get_by_therapist(
            db, therapist_id=current_user.id, skip=skip, limit=limit
        )
    
    # Convert ORM models to Pydantic schemas
    sessions_response = [convert_session_to_response(session) for session in sessions_orm]
    total = len(sessions_response)
    
    return ChatSessionList(total=total, sessions=sessions_response)


@router.get("/sessions/{session_id}", response_model=ChatSessionResponse)
def get_chat_session(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get a specific chat session with all messages
    """
    session = chat_session_crud.get(db, id=session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session with id {session_id} not found"
        )
    
    # Verify ownership
    if session.therapist_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this chat session"
        )
    
    # Convert ORM model to Pydantic schema
    return convert_session_to_response(session)


@router.patch("/sessions/{session_id}", response_model=ChatSessionResponse)
def update_chat_session(
    session_id: int,
    session_in: ChatSessionUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Update a chat session
    """
    session = chat_session_crud.get(db, id=session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session with id {session_id} not found"
        )
    
    # Verify ownership
    if session.therapist_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this chat session"
        )
    
    updated_session = chat_session_crud.update(db, db_obj=session, obj_in=session_in)
    
    # Convert ORM model to Pydantic schema
    return convert_session_to_response(updated_session)


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chat_session(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Delete a chat session
    """
    session = chat_session_crud.get(db, id=session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session with id {session_id} not found"
        )
    
    # Verify ownership
    if session.therapist_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this chat session"
        )
    
    chat_session_crud.delete(db, id=session_id)


@router.post("/chat", response_model=ChatResponse)
def send_message(
    chat_request: ChatRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Send a message in the chat and get AI response
    
    This endpoint handles the conversational AI interaction for activity creation.
    It uses LangGraph agents to process user requests intelligently.
    """
    # Extract JWT token from Authorization header
    auth_header = request.headers.get("Authorization", "")
    auth_token = auth_header.replace("Bearer ", "") if auth_header.startswith("Bearer ") else None
    
    # Get or create session
    if chat_request.session_id:
        session = chat_session_crud.get(db, id=chat_request.session_id)
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Chat session with id {chat_request.session_id} not found"
            )
        
        # Verify ownership
        if session.therapist_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this chat session"
            )
    else:
        # Create new session
        session = chat_session_crud.create_with_therapist(
            db,
            obj_in=ChatSessionCreate(title="Nova Conversa"),
            therapist_id=current_user.id
        )
    
    # Save user message
    user_message = chat_message_crud.create_message(
        db,
        session_id=session.id,
        role="user",
        content=chat_request.message,
        message_metadata=json.dumps({"mentioned_patients": chat_request.mentioned_patients}) if chat_request.mentioned_patients else None
    )
    
    # Get conversation history
    conversation_history = chat_message_crud.get_conversation_history(
        db, session_id=session.id
    )
    
    # Extract patient IDs from conversation context (from previous messages' metadata)
    context_patient_ids = []
    
    for idx, msg in enumerate(conversation_history):
        if msg.get("metadata"):
            try:
                metadata = msg["metadata"] if isinstance(msg["metadata"], dict) else json.loads(msg["metadata"])
                
                if "mentioned_patients" in metadata and metadata["mentioned_patients"]:
                    patient_ids = metadata["mentioned_patients"]
                    logger.info(f"Found mentioned_patients in message {idx}: {patient_ids}")
                    if isinstance(patient_ids, list):
                        context_patient_ids.extend(patient_ids)
                    else:
                        context_patient_ids.append(patient_ids)
            except (json.JSONDecodeError, TypeError) as e:
                logger.warning(f"Error parsing metadata for message {idx}: {e}")
                pass
    
    # Deduplicate context patient IDs and keep last occurrence order
    seen = set()
    unique_context_ids = []
    for pid in reversed(context_patient_ids):
        if pid not in seen:
            seen.add(pid)
            unique_context_ids.insert(0, pid)
    
    context_patient_ids = unique_context_ids
    
    # Remove the last message (we just added it) to avoid duplication
    conversation_history = conversation_history[:-1]
    
    # Process with AI assistant
    try:
        assistant = ActivityCreationAssistant(db)
        
        result = assistant.process_message(
            message=chat_request.message,
            conversation_history=conversation_history,
            mentioned_patients=chat_request.mentioned_patients or [],
            auth_token=auth_token,
            current_patient_ids=context_patient_ids  # Pass conversation context
        )
        
    except ValueError as e:
        logger.error(f"AI configuration error: {str(e)}")
        logger.error(traceback.format_exc())
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"AI service configuration error: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Error in AI processing: {str(e)}")
        logger.error(traceback.format_exc())
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing with AI assistant: {str(e)}"
        )
    
    if not result.get("success"):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing message: {result.get('error', 'Unknown error')}"
        )
    
    # Get the assistant's response (last message)
    assistant_response_content = result["messages"][-1]["content"]
    
    # Check if user wants to save activity (confirmed creation)
    activity_id = None
    wants_to_save = result.get("wants_to_save", False)
    activity_draft = result.get("activity_draft")
    
    # If no draft in result, try to find it in conversation history
    # This happens when user confirms in a follow-up message
    if wants_to_save and not activity_draft:
        for msg in reversed(conversation_history):
            if msg.get("metadata") and isinstance(msg.get("metadata"), dict):
                draft = msg["metadata"].get("activity_draft")
                if draft:
                    activity_draft = draft
                    break
    
    if wants_to_save and activity_draft:
        
        try:
            from app.services.phy_code_generator import get_phy_code_generator
            
            # Get patient info
            patient_id = activity_draft.get("patient_id")
            patient = patient_crud.get(db, id=patient_id) if patient_id else None
            
            if not patient:
                assistant_response_content = f"Erro: Paciente não encontrado.\n\n{assistant_response_content}"
            else:
                patient_name = patient.full_name if hasattr(patient, 'full_name') else patient.username
                
                # Generate Physio Lang code
                code_generator = get_phy_code_generator()
                source_code = code_generator.generate_from_activity(
                    activity_name=activity_draft.get("activity_name", "Atividade Gerada"),
                    patient_name=patient_name,
                    steps=activity_draft.get("steps", []),
                    activity_type=activity_draft.get("activity_name", "grip_exercise")
                )
                
                # Make internal API call to create activity
                # Use activity_crud directly since we're already in the backend
                from app.schemas.activity import ActivityCreate
                
                # Prepare activity data with steps as JSON
                grip_type = None
                steps_for_db = []
                
                if activity_draft.get("steps"):
                    for idx, step in enumerate(activity_draft.get("steps", [])):
                        # Extract grip type from first grip step
                        if step.get("type") == "grip" and step.get("gripType") and not grip_type:
                            grip_type = step.get("gripType")
                        
                        # Prepare step for database with status
                        step_with_status = {**step, "status": "pending"}
                        steps_for_db.append(step_with_status)
                
                activity_create = ActivityCreate(
                    patient_id=patient_id,
                    therapist_id=current_user.id,
                    type=activity_draft.get("activity_name", "Atividade Gerada"),
                    status="pending",
                    grip=grip_type,
                    date=dt.now(),
                    source_code=source_code,
                    steps=steps_for_db if steps_for_db else None
                )
                
                logger.info(f"Creating activity with data: {activity_create.model_dump()}")
                
                # Create activity using CRUD
                created_activity = activity_crud.create(db, obj_in=activity_create)
                activity_id = created_activity.id
                
                # Commit the transaction to ensure it's saved
                db.commit()
                db.refresh(created_activity)
                
                logger.info(f"Activity committed to database with ID: {activity_id}")
                
                # Verify it was created
                verify_activity = activity_crud.get(db, id=activity_id)
                if not verify_activity:
                    raise Exception(f"Activity {activity_id} not found after creation!")
                
                logger.info(f"Activity verified in database: {verify_activity.id}, type: {verify_activity.type}")
                
                # Update session
                chat_session_crud.mark_as_completed(db, session_id=session.id, activity_id=activity_id)
                
                logger.info(f"Activity created successfully with ID: {activity_id}")
                
                # Update response to confirm creation
                assistant_response_content = f"Atividade '{activity_draft.get('activity_name')}' criada com sucesso!\n\nID da Atividade: {activity_id}\nPaciente: {patient_name}\n\nVocê será redirecionado para visualizar os detalhes da atividade."
                
        except Exception as e:
            logger.error(f"Error creating activity: {e}")
            logger.error(traceback.format_exc())
            # Don't fail the whole request, just log the error
            assistant_response_content = f"❌ Erro ao criar atividade: {str(e)}\n\n{assistant_response_content}"
    
    # Save assistant message
    assistant_message_orm = chat_message_crud.create_message(
        db,
        session_id=session.id,
        role="assistant",
        content=assistant_response_content,
        message_metadata=json.dumps({
            "patient_context": result.get("patient_context"),
            "activity_draft": result.get("activity_draft"),
            "mentioned_patients": result.get("current_patient_ids", []),  # Save updated context
            "activity_id": activity_id,  # Include created activity ID
            "wants_to_save": wants_to_save
        })
    )
    
    # Convert ORM model to Pydantic schema with proper metadata handling
    message_metadata_dict = None
    if assistant_message_orm.message_metadata:
        try:
            message_metadata_dict = json.loads(assistant_message_orm.message_metadata)
        except:
            message_metadata_dict = {}
    
    assistant_message_response = ChatMessageResponse(
        id=assistant_message_orm.id,
        session_id=assistant_message_orm.session_id,
        role=assistant_message_orm.role,
        content=assistant_message_orm.content,
        metadata=message_metadata_dict,
        created_at=assistant_message_orm.created_at
    )
    
    # Generate suggested actions
    suggested_actions = []
    if activity_id:
        # Activity was created, suggest viewing it
        suggested_actions.append(f"Ver atividade criada")
    elif result.get("activity_draft"):
        suggested_actions.extend([
            "Criar esta atividade",
            "Modificar a atividade",
            "Ver mais detalhes"
        ])
    elif result.get("patient_context") and result["patient_context"].get("activities"):
        suggested_actions.append("Criar atividade baseada no histórico")
    
    return ChatResponse(
        session_id=session.id,
        message=assistant_message_response,
        suggested_actions=suggested_actions if suggested_actions else None,
        activity_id=activity_id  # Include activity_id if created
    )


@router.post("/generate-activity", response_model=ActivityGenerationResponse)
def generate_activity(
    request: ActivityGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Generate an activity from a chat session
    
    This endpoint extracts the activity draft from the chat context
    and prepares it for creation in the activity system.
    """
    session = chat_session_crud.get(db, id=request.session_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session with id {request.session_id} not found"
        )
    # Verify ownership
    if session.therapist_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this chat session"
        )
    
    # Get last assistant message with activity draft
    messages = chat_message_crud.get_by_session(db, session_id=session.id)
    
    activity_draft = None
    for message in reversed(messages):
        if message.role == "assistant" and message.message_metadata:
            try:
                metadata = json.loads(message.message_metadata)
                if metadata.get("activity_draft"):
                    activity_draft = metadata["activity_draft"]
                    break
            except:
                continue
    
    if not activity_draft:
        logger.error("No activity draft found in this chat session")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No activity draft found in this chat session"
        )
    
    # Apply modifications if requested
    if request.modifications:
        # Use AI to modify the draft
        assistant = ActivityCreationAssistant(db)
        conversation_history = chat_message_crud.get_conversation_history(
            db, session_id=session.id
        )

        modification_message = f"Modifique a atividade com as seguintes alterações: {request.modifications}"
        
        result = assistant.process_message(
            message=modification_message,
            conversation_history=conversation_history,
            mentioned_patients=[]
        )
        
        if result.get("success") and result.get("activity_draft"):
            activity_draft = result["activity_draft"]
    
    # Generate Physio Lang source code from activity draft
    try:
        code_generator = get_phy_code_generator()
        
        # Get patient info for code generation
        patient_id = activity_draft.get("patient_id", 0)
        patient = patient_crud.get(db, id=patient_id) if patient_id else None
        patient_name = patient.full_name if (patient and hasattr(patient, 'full_name')) else (patient.username if patient else None)
        
        generated_code = code_generator.generate_from_activity(
            activity_name=activity_draft.get("activity_name", "Atividade Gerada"),
            patient_name=patient_name,
            steps=activity_draft.get("steps", []),
            activity_type=activity_draft.get("activity_name", "grip_exercise")
        )
    except Exception as e:
        logger.error(f"Error generating code: {e}")
        generated_code = generate_activity_from_draft(activity_draft)  # Fallback
    
    # Create activity in database if create_in_db is True
    activity_ids = []
    created_count = 0

    if request.create_in_db:
        try:
            from app.schemas.activity import ActivityCreate
            
            # Check if creating for multiple patients
            patient_ids = activity_draft.get("patient_ids", [activity_draft.get("patient_id")])
            multiple_patients = activity_draft.get("multiple_patients", False)
                        
            # Extract grip type and prepare steps as JSON
            steps_data = activity_draft.get("steps", [])
            steps_for_db = []
            grip_type = None
            
            for idx, step in enumerate(steps_data):
                # Extract grip type from first grip step
                if step.get("type") == "grip" and step.get("gripType") and not grip_type:
                    grip_type = step.get("gripType")
                    logger.info(f"Found grip type: {grip_type}")
                
                # Prepare step for database with status
                step_with_status = {**step, "status": "pending"}
                steps_for_db.append(step_with_status)
            
            # Create activity for each patient
            for patient_id in patient_ids:                
                # Prepare ActivityCreate with steps as JSON column
                activity_data = {
                    "patient_id": patient_id,
                    "therapist_id": current_user.id,
                    "type": activity_draft.get("activity_name", "Atividade Gerada"),
                    "status": "pending",
                    "grip": grip_type,
                    "date": dt.now(),
                    "source_code": generated_code,
                    "steps": steps_for_db if steps_for_db else None
                }
                                
                activity_create = ActivityCreate(**activity_data)
                created_activity = activity_crud.create(db, obj_in=activity_create)
                
                # Commit explicitly
                db.commit()
                
                # Refresh to ensure we have latest data
                db.refresh(created_activity)
                
                # Verify it exists in DB
                verify_activity = activity_crud.get(db, id=created_activity.id)
                if verify_activity:
                    activity_ids.append(created_activity.id)
                    created_count += 1
                else:
                    raise Exception("Activity creation verification failed")
            
            # Update chat session - mark with first activity if single, or leave activity_id null if multiple
            first_activity_id = activity_ids[0] if activity_ids else None
            if not multiple_patients:
                chat_session_crud.mark_as_completed(db, session_id=session.id, activity_id=first_activity_id)
            
            # Create success message(s)
            if multiple_patients and len(activity_ids) > 1:
                # Multiple patients - create one message with buttons for each
                success_message = f"Atividade cadastrada com sucesso para **{len(activity_ids)} pacientes**!"
                
                # Create metadata with all activity IDs
                activities_metadata = []
                for idx, activity_id in enumerate(activity_ids):
                    patient = patient_crud.get(db, id=patient_ids[idx])
                    activities_metadata.append({
                        "activity_id": activity_id,
                        "patient_id": patient_ids[idx],
                        "patient_name": patient.username if patient else f"paciente {patient_ids[idx]}"
                    })
                
                chat_message_crud.create_message(
                    db,
                    session_id=session.id,
                    role="assistant",
                    content=success_message,
                    message_metadata=json.dumps({
                        "activities": activities_metadata,
                        "multiple_activities": True
                    })
                )
            else:
                # Single patient - simple message with button
                patient = patient_crud.get(db, id=patient_ids[0])
                patient_name = patient.username if patient else f"paciente {patient_ids[0]}"
                
                success_message = f"Atividade cadastrada com sucesso para **{patient_name}**!"
                
                chat_message_crud.create_message(
                    db,
                    session_id=session.id,
                    role="assistant",
                    content=success_message,
                    message_metadata=json.dumps({
                        "activity_id": activity_ids[0],
                        "patient_id": patient_ids[0],
                        "activity_name": activity_draft.get("activity_name", "Atividade"),
                        "show_button": True
                    })
                )
                        
        except Exception as e:
            logger.error(f"❌ Error creating activity in database: {e}")
            logger.error(f"Exception type: {type(e).__name__}")
            logger.error(f"Exception details: {str(e)}")
            import traceback
            logger.error(f"Traceback:\n{traceback.format_exc()}")
            
            # Rollback on error
            db.rollback()
            
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating activity: {str(e)}"
            )
        
    return ActivityGenerationResponse(
        activity_name=activity_draft.get("activity_name", "Atividade Gerada"),
        patient_id=activity_draft.get("patient_id", 0),
        steps=activity_draft.get("steps", []),
        generated_code=generated_code,
        activity_id=activity_ids[0] if activity_ids else None,
        message=f"{created_count} atividade(s) criada(s) com sucesso!" if activity_ids else "Atividade gerada com sucesso! Você pode revisar e criar a atividade."
    )


@router.get("/sessions/{session_id}/messages", response_model=List[ChatMessageResponse])
def get_session_messages(
    session_id: int,
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get all messages from a chat session
    """
    session = chat_session_crud.get(db, id=session_id)
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chat session with id {session_id} not found"
        )
    
    # Verify ownership
    if session.therapist_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this chat session"
        )
    
    messages = chat_message_crud.get_by_session(
        db, session_id=session_id, skip=skip, limit=limit
    )
    
    return messages
