"""
LangGraph Agents System for Activity Creation Assistant

This module implements a modular agent system using LangGraph and OpenAI GPT-4o-mini
to assist therapists in creating rehabilitation activities through conversational AI.
"""

from typing import TypedDict, Annotated, Sequence, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
import operator
import json
import re
import requests
from datetime import datetime

from openai import OpenAI
from sqlalchemy.orm import Session

from config.settings import settings
from app.crud.patient import patient_crud
from app.crud.activity import activity_crud


# State definition for the agent graph
class AgentState(TypedDict):
    """State object that flows through the agent graph"""
    messages: Annotated[Sequence[dict], operator.add]
    patient_context: Optional[Dict[str, Any]]
    mentioned_patients: List[int]
    current_patient_ids: List[int]  # Patients currently in conversation context
    activity_draft: Optional[Dict[str, Any]]
    latest_activity_from_context: Optional[Dict[str, Any]]  # Latest activity mentioned in conversation
    next_action: str
    out_of_scope_message: Optional[str]  # Message for out-of-scope requests
    db: Any  # SQLAlchemy Session
    auth_token: Optional[str]  # JWT token for API requests


class ActivityCreationAssistant:
    """
    Main assistant class that orchestrates the LangGraph workflow
    for activity creation with conversational AI
    """
    
    def __init__(self, db: Session):
        self.db = db
        # Initialize OpenAI client without proxies parameter for v1.x compatibility
        if settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            raise ValueError("OPENAI_API_KEY not configured in settings")
        self.graph = self._build_graph()
        
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("analyze_intent", self._analyze_intent)
        workflow.add_node("fetch_patient_info", self._fetch_patient_info)
        workflow.add_node("fetch_activity_history", self._fetch_activity_history)
        workflow.add_node("draft_activity", self._draft_activity)
        workflow.add_node("confirm_create_activity", self._confirm_create_activity)
        workflow.add_node("respond", self._generate_response)
        
        # Define edges
        workflow.set_entry_point("analyze_intent")
        
        workflow.add_conditional_edges(
            "analyze_intent",
            self._route_after_intent,
            {
                "fetch_patient_info": "fetch_patient_info",
                "fetch_activity_history": "fetch_activity_history",
                "draft_activity": "draft_activity",
                "confirm_create_activity": "confirm_create_activity",
                "general_conversation": "respond",
                "respond": "respond",
            }
        )
        
        workflow.add_edge("fetch_patient_info", "respond")
        workflow.add_edge("fetch_activity_history", "respond")
        workflow.add_edge("draft_activity", "respond")
        workflow.add_edge("confirm_create_activity", "respond")
        workflow.add_edge("respond", END)
        
        return workflow.compile()
    
    def _analyze_intent(self, state: AgentState) -> AgentState:
        """
        Analyze user intent using rule-based logic (simplified from GPT-based)
        This is more reliable and faster than using GPT for intent classification
        """
        last_message = state["messages"][-1]["content"]
        current_patient_ids = state.get("current_patient_ids", [])
        
        # STEP 1: Validate if request is within agent's scope
        msg_lower = last_message.lower().strip()
        
        # Out of scope keywords - topics the agent should NOT handle
        out_of_scope_topics = [
            # Patient CRUD operations
            ("criar paciente", "cadastrar paciente", "adicionar paciente", "novo paciente", "criar novo paciente"),
            ("editar paciente", "modificar paciente", "atualizar paciente", "alterar paciente"),
            ("deletar paciente", "excluir paciente", "remover paciente", "apagar paciente"),
            # General unrelated topics
            ("previsão do tempo", "clima", "temperatura"),
            ("futebol", "jogo", "placar"),
            ("receita", "comida", "restaurante"),
            ("filme", "série", "cinema"),
            ("música", "canção"),
            ("piada", "conte uma piada"),
            ("história", "conte uma história"),
        ]
        
        # Check if message is out of scope
        for topic_group in out_of_scope_topics:
            if any(topic in msg_lower for topic in topic_group):
                # Patient CRUD operations - specific message
                if any(keyword in msg_lower for keyword in ["criar paciente", "editar paciente", "deletar paciente", "excluir paciente", "cadastrar paciente", "novo paciente"]):
                    state["next_action"] = "respond"
                    state["wants_to_save"] = False
                    state["out_of_scope_message"] = "Desculpe, mas não tenho permissão para criar, editar ou deletar pacientes. Essa operação deve ser feita através da interface de gerenciamento de pacientes. Posso ajudá-lo a criar atividades para pacientes existentes."
                    print(f"INTENT: out_of_scope (patient CRUD operation)")
                    return state
                else:
                    # General out of scope topics
                    state["next_action"] = "respond"
                    state["wants_to_save"] = False
                    state["out_of_scope_message"] = "Desculpe, mas sou especializado apenas em ajudar a criar e gerenciar atividades de reabilitação. Não fui treinado para responder sobre outros assuntos. Como posso ajudá-lo com atividades de reabilitação?"
                    print(f"INTENT: out_of_scope (general topic)")
                    return state
        
        # Extract patient IDs from @mentions
        regex_patient_ids = []
        matches = re.findall(r'@(\d+)', last_message, re.IGNORECASE)
        regex_patient_ids = [int(m) for m in matches]
        
        print(f"\n========== INTENT ANALYSIS ==========")
        print(f"Message: {last_message}")
        print(f"Extracted IDs from @: {regex_patient_ids}")
        print(f"Context IDs: {current_patient_ids}")
        
        # Check for activity draft in previous messages (from ASSISTANT messages too!)
        has_activity_draft = False
        latest_activity_from_context = None
        
        for msg in reversed(state.get("messages", [])):
            if msg.get("role") == "assistant":
                # Check metadata FIRST as it is more reliable
                metadata = msg.get("metadata")
                if metadata and isinstance(metadata, dict):
                    if metadata.get("activity_draft"):
                        latest_activity_from_context = metadata["activity_draft"]
                        has_activity_draft = True
                        print(f"Extracted activity draft from metadata: {latest_activity_from_context.get('activity_name')}")
                        break
                    # Also check patient_context for activity history
                    elif metadata.get("patient_context") and metadata["patient_context"].get("activities"):
                        # Get the activity mentioned in the response
                        for pid, acts in metadata["patient_context"]["activities"].items():
                            if acts:
                                latest_activity_from_context = acts[0]  # Most recent
                                print(f"Extracted latest activity from patient context: {latest_activity_from_context.get('type')}")
                                break
                
                # Fallback to content analysis
                content_lower = msg.get("content", "").lower()
                if "steps:" in content_lower or "grip:" in content_lower or "rascunho" in content_lower or "proposta de atividade" in content_lower:
                    has_activity_draft = True
                    print("Found activity draft in assistant message (content)")
                    break
        
        # Store latest activity for replication
        if latest_activity_from_context:
            state["latest_activity_from_context"] = latest_activity_from_context
        
        # Combine IDs: new mentions take priority, fall back to context
        if regex_patient_ids:
            combined_ids = regex_patient_ids
            print(f"Using new mentions: {combined_ids}")
        elif current_patient_ids:
            combined_ids = current_patient_ids
            print(f"Using context IDs: {combined_ids}")
        else:
            combined_ids = []
            print("No patient IDs available")
        
        # Rule-based intent detection
        msg_lower = last_message.lower().strip()
        
        # Keywords for different intents (order matters - more specific first)
        # HISTORY/LIST keywords (highest priority - these are explicit requests to see data)
        history_keywords = ["lista", "liste", "mostre", "quais foram", "últimas atividades", "histórico", "ver atividades", "atividades anteriores", "atividades cadastradas"]
        
        # INFO keywords (questions about patient data - NOT activities)
        info_keywords = ["qual a clínica", "qual clínica", "quando cadastr", "data de cadastro", "informações do paciente", "dados do paciente"]
        
        # CONFIRMATION keywords (confirming an action)
        confirm_keywords = ["sim", "confirmar", "confirma", "pode criar", "pode cadastrar", "ok", "tudo bem", "perfeito", "isso mesmo"]
        
        # CREATION keywords (but only if NOT asking for history/info first)
        activity_create_keywords = [
            # Infinitivo - variações com "atividade"
            "criar atividade", "cadastrar atividade", "nova atividade", 
            "preciso criar", "criar uma atividade", "gerar atividade",
            "gerar uma atividade", "monte uma atividade", "monte atividade", 
            "fazer uma atividade", "criar um exercício", "gerar exercício", 
            "fazer exercício", "criar exercício", "criar uma rotina",
            "gerar rotina", "criar rotina", "criar treino", "gerar treino",
            "criar uma rotina", "criar um treino",
            
            # Imperativo (comandos diretos) - variações
            "crie atividade", "crie uma atividade", "crie um exercício",
            "gere atividade", "gere uma atividade", "gere exercício",
            "cadastre atividade", "cadastre uma atividade",
            "monte atividade", "monte uma atividade",
            "faça atividade", "faça uma atividade", "faça exercício",
            "crie exercício", "crie rotina", "crie treino",
            "gere exercício", "gere rotina", "gere treino",
            
            # Variações com sinônimos
            "preciso de uma atividade", "preciso de um exercício",
            "quero criar", "quero fazer", "quero gerar",
            "preciso de atividade", "preciso de exercício",
            
            # Formas mais naturais de pedir
            "me ajude a criar", "me ajude a fazer", "me ajude a gerar",
            "pode criar", "pode fazer", "pode gerar",
            "poderia criar", "poderia fazer", "poderia gerar",
        ]
        
        # Check intents in priority order
        wants_history = any(keyword in msg_lower for keyword in history_keywords)
        wants_patient_info = any(keyword in msg_lower for keyword in info_keywords)
        is_confirmation = any(keyword in msg_lower for keyword in confirm_keywords)
        wants_to_create = any(keyword in msg_lower for keyword in activity_create_keywords)
        
        # Check if message asks for listing/showing BEFORE creating
        asking_to_list_first = any(phrase in msg_lower for phrase in ["liste", "mostre", "quais", "lista a", "lista as", "última atividade"])
        asking_for_help_to_create = "ajuda" in msg_lower and "criar" in msg_lower
        
        # Check if user is referencing a previous activity (wants to replicate/modify)
        referencing_previous_activity = any(phrase in msg_lower for phrase in ["essa atividade", "mesma atividade", "atividade anterior", "parecida", "similar", "igual"])
        
        print(f"Keywords detected: history={wants_history}, patient_info={wants_patient_info}, confirm={is_confirmation}, create={wants_to_create}")
        print(f"Asking to list first: {asking_to_list_first}, Help to create: {asking_for_help_to_create}, Referencing previous: {referencing_previous_activity}")
        print(f"Has draft: {has_activity_draft}")
        
        # Decision logic (priority order is critical)
        if wants_history or (asking_to_list_first and not is_confirmation):
            # User explicitly wants to see history/list - HIGHEST PRIORITY
            state["next_action"] = "fetch_activity_history"
            state["current_patient_ids"] = combined_ids
            state["wants_to_save"] = False
            print(f"INTENT: fetch_activity_history (user asked to list/show for patients {combined_ids})")
        elif wants_patient_info and combined_ids:
            # User asking for patient-specific information (clinic, registration date, etc)
            state["next_action"] = "fetch_patient_info"
            state["current_patient_ids"] = combined_ids
            state["wants_to_save"] = False
            print(f"INTENT: fetch_patient_info (asking info about patients {combined_ids})")
        elif is_confirmation and has_activity_draft and combined_ids:
            # Confirming existing draft with patient context
            state["next_action"] = "confirm_create_activity"
            state["wants_to_save"] = True
            print(f"INTENT: confirm_create_activity (save draft for patients {combined_ids})")
        elif referencing_previous_activity and regex_patient_ids:
            # User wants to create similar activity for a NEW patient
            # Keep the activity_draft from context but update patient
            state["next_action"] = "draft_activity"
            state["current_patient_ids"] = combined_ids
            state["wants_to_save"] = False
            print(f"INTENT: draft_activity (replicate previous activity for new patient {combined_ids})")
        elif is_confirmation and has_activity_draft and not combined_ids:
            # Wants to confirm but no patient context - ask for it
            state["next_action"] = "respond"
            state["wants_to_save"] = False
            print("INTENT: respond (ask for patient - missing context)")
        elif (wants_to_create or asking_for_help_to_create) and combined_ids and not has_activity_draft:
            # Wants to create NEW activity with patient context (but not asking to list first)
            state["next_action"] = "draft_activity"
            state["wants_to_save"] = False
            print(f"INTENT: draft_activity (new activity for patients {combined_ids})")
        elif (wants_to_create or asking_for_help_to_create) and not combined_ids:
            # Wants activity but no patient - ask for patient
            state["next_action"] = "respond"
            state["wants_to_save"] = False
            print("INTENT: respond (ask for patient)")
        else:
            # General conversation or unclear intent
            state["next_action"] = "respond"
            state["wants_to_save"] = False
            print("INTENT: respond (general conversation)")
        
        # Restore activity draft from context if available and not already set
        if not state.get("activity_draft") and latest_activity_from_context:
            print(f"Restoring activity draft from context for modification: {latest_activity_from_context.get('activity_name')}")
            state["activity_draft"] = latest_activity_from_context
        
        # Check for modification intent (overrides respond if we have a draft)
        modification_keywords = ["mudar", "alterar", "trocar", "modificar", "ajustar", "corrigir", "passo", "segundos", "tempo", "duração", "vez", "vezes"]
        wants_modification = any(keyword in msg_lower for keyword in modification_keywords)
        
        if wants_modification and (state.get("activity_draft") or has_activity_draft) and state["next_action"] == "respond":
            state["next_action"] = "draft_activity"
            print(f"INTENT: draft_activity (modification detected)")
        
        # Set state variables
        state["mentioned_patients"] = combined_ids
        state["current_patient_ids"] = combined_ids if combined_ids else current_patient_ids
        
        print(f"Final: action={state['next_action']}, patients={state['mentioned_patients']}, context={state['current_patient_ids']}, save={state.get('wants_to_save', False)}")
        print(f"=====================================\n")
        
        return state
    
    def _route_after_intent(self, state: AgentState) -> str:
        """Router function to determine next node based on intent"""
        return state.get("next_action", "respond")
    
    def _fetch_patient_info(self, state: AgentState) -> AgentState:
        """Fetch patient information from API"""
        patient_ids = state.get("mentioned_patients", [])
        auth_token = state.get("auth_token")
        
        if not patient_ids:
            return state
        
        patients_info = []
        headers = {"Authorization": f"Bearer {auth_token}"} if auth_token else {}
        
        for patient_id in patient_ids:
            try:
                # Make HTTP request to patient API
                response = requests.get(
                    f"http://localhost:8000/api/patients/{patient_id}",
                    headers=headers,
                    timeout=5
                )
                
                if response.status_code == 200:
                    patient_data = response.json()
                    patients_info.append({
                        "id": patient_data.get("id"),
                        "username": patient_data.get("username"),
                        "clinic": patient_data.get("clinic"),
                        "created_at": patient_data.get("created_at"),
                        "full_name": patient_data.get("full_name"),
                        "birth_date": patient_data.get("birth_date"),
                        "condition": patient_data.get("condition"),
                    })
                else:
                    print(f"Error fetching patient {patient_id}: Status {response.status_code}")
            except Exception as e:
                print(f"Error fetching patient {patient_id}: {e}")
        
        state["patient_context"] = {
            "patients": patients_info,
            "count": len(patients_info)
        }
        
        return state
    
    def _fetch_activity_history(self, state: AgentState) -> AgentState:
        """Fetch activity history for mentioned patients from API"""
        patient_ids = state.get("mentioned_patients", [])
        auth_token = state.get("auth_token")
        
        if not patient_ids:
            return state
        
        activities_by_patient = {}
        headers = {"Authorization": f"Bearer {auth_token}"} if auth_token else {}
        
        for patient_id in patient_ids:
            try:
                # Make HTTP request to activities API
                response = requests.get(
                    f"http://localhost:8000/api/activities/patient/{patient_id}",
                    headers=headers,
                    params={"skip": 0, "limit": 10},
                    timeout=5
                )
                
                if response.status_code == 200:
                    activities_data = response.json()
                    activities_by_patient[patient_id] = [
                        {
                            "id": act.get("id"),
                            "type": act.get("type"),
                            "status": act.get("status"),
                            "grip": act.get("grip"),
                            "date": act.get("date"),
                            "created_at": act.get("created_at"),
                            "total_duration": act.get("total_duration"),
                            "steps": [
                                {
                                    "type": step.get("type"),
                                    "gripType": step.get("gripType"),
                                    "duration": step.get("duration"),
                                    "status": step.get("status", "pending")
                                }
                                for step in (act.get("steps") or [])
                            ]
                        }
                        for act in activities_data
                    ]
                else:
                    print(f"Error fetching activities for patient {patient_id}: Status {response.status_code}")
                    activities_by_patient[patient_id] = []
            except Exception as e:
                print(f"Error fetching activities for patient {patient_id}: {e}")
                activities_by_patient[patient_id] = []
        
        if not state.get("patient_context"):
            state["patient_context"] = {}
        
        state["patient_context"]["activities"] = activities_by_patient
        
        return state
    
    def _draft_activity(self, state: AgentState) -> AgentState:
        """
        Draft an activity based on conversation context
        Uses OpenAI to generate activity structure
        Can reuse previous activity if user is referencing it
        Supports creating for multiple patients when mentioned
        """
        last_message = state["messages"][-1]["content"]
        patient_context = state.get("patient_context", {})
        patient_ids = state.get("mentioned_patients", [])
        existing_draft = state.get("activity_draft")
        latest_activity_from_context = state.get("latest_activity_from_context")

        # If no patient mentioned, try to get from existing draft or context
        if not patient_ids:
            # Try existing draft first
            if existing_draft and existing_draft.get("patient_id"):
                patient_ids = existing_draft.get("patient_ids", [existing_draft.get("patient_id")])
                print(f"Using patient IDs from existing draft: {patient_ids}")
            # Then try latest activity from context
            elif latest_activity_from_context and latest_activity_from_context.get("patient_id"):
                patient_ids = [latest_activity_from_context.get("patient_id")]
                print(f"Using patient ID from context activity: {patient_ids}")
            # Finally try current_patient_ids from state
            elif state.get("current_patient_ids"):
                patient_ids = state.get("current_patient_ids")
                print(f"Using current_patient_ids from state: {patient_ids}")
            else:
                print("ERROR: No patient IDs available for drafting activity")
                state["activity_draft"] = None
                return state
        
        # Check if user wants to create for multiple patients
        msg_lower = last_message.lower()
        multiple_patients = any(phrase in msg_lower for phrase in ["ambos", "todos", "para os", "para @"])
        
        # Check if user is referencing a previous activity
        referencing_previous = any(phrase in msg_lower for phrase in ["essa atividade", "essa mesma atividade", "mesma atividade", "atividade anterior", "parecida", "similar", "igual", "última atividade"])
        
        # Priority 1: Use activity from assistant's context (most recent conversation)
        if referencing_previous and latest_activity_from_context:
            print(f"Reusing activity from assistant context: {latest_activity_from_context.get('type') or latest_activity_from_context.get('activity_name')}")
            
            # Extract steps from the activity
            steps = latest_activity_from_context.get("steps", [])
            activity_name = latest_activity_from_context.get("type") or latest_activity_from_context.get("activity_name", "Atividade de Reabilitação")
            
            # Create draft based on the previous activity
            # Support multiple patients if mentioned
            state["activity_draft"] = {
                "activity_name": activity_name,
                "patient_ids": patient_ids if multiple_patients and len(patient_ids) > 1 else [patient_ids[0]],
                "description": f"Atividade similar à anterior",
                "steps": steps,
                "multiple_patients": multiple_patients and len(patient_ids) > 1
            }
            print(f"✅ Activity draft created from context with {len(steps)} steps")
            return state
        
        # Priority 2: If referencing previous activity and we have activities in patient_context
        if referencing_previous and patient_context and patient_context.get("activities"):
            # Get activities from any patient in context (to allow copying between patients)
            all_activities = []
            for pid, acts in patient_context["activities"].items():
                all_activities.extend(acts)
            
            if all_activities:
                # Use the most recent activity as template
                latest_activity = all_activities[0]  # Already sorted by date
                print(f"Reusing activity structure from activity {latest_activity.get('id')}")
                
                # Create draft based on the previous activity
                # Support multiple patients if mentioned
                state["activity_draft"] = {
                    "activity_name": latest_activity.get("type", "Atividade de Reabilitação"),
                    "patient_ids": patient_ids if multiple_patients and len(patient_ids) > 1 else [patient_ids[0]],
                    "description": f"Atividade similar à anterior",
                    "steps": latest_activity.get("steps", []),
                    "multiple_patients": multiple_patients and len(patient_ids) > 1
                }
                return state
        
        # For new activities, use first patient or all if explicitly mentioned
        target_patient_ids = patient_ids if (multiple_patients and len(patient_ids) > 1) else [patient_ids[0]]
        patient_id = target_patient_ids[0]  # Use first for GPT generation
        
        # Check if this is a modification request
        is_modification = existing_draft is not None

        if is_modification:
            system_prompt = """You are an expert rehabilitation therapist assistant.
            The user wants to MODIFY an existing activity draft.

            IMPORTANT: You must keep ALL properties of the existing draft and ONLY change what the user specifically asks to modify.

            Rules for modification:
            1. Keep the same activity_name unless user asks to change it
            2. Keep the same patient_id (NEVER change this)
            3. Keep all steps that user didn't ask to modify
            4. Only modify the specific step/property the user mentioned
            5. If user says "change step 2 duration to 10 seconds", only change step 2's duration, keep everything else

            Generate a JSON object with:
            - activity_name: string (keep from existing unless asked to change)
            - patient_id: integer (MUST keep from existing draft)
            - description: string describing the activity
            - steps: array of step objects, each with:
              - type: "grip", "hold", "release", or "free_movement"
              - gripType: (if type is grip) one of ["pinch", "power", "lateral", "palmar", "tripod", "pulp"]
              - duration: (if type is hold) number in seconds
              - description: string (for free_movement, describe the movement the patient should perform freely)
            """
        else:
            system_prompt = """You are an expert rehabilitation therapist assistant.
            Based on the conversation and patient context, draft a rehabilitation activity.

            If the user mentions a previous activity or asks for something similar, try to use the context provided.

            Generate a JSON object with:
            - activity_name: string (descriptive name for the activity)
            - patient_id: integer (MUST use the provided patient_id)
            - description: string describing the activity
            - steps: array of step objects, each with:
              - type: "grip", "hold", "release", or "free_movement"
              - gripType: (if type is grip) one of ["pinch", "power", "lateral", "palmar", "tripod", "pulp"]
              - duration: (if type is hold) number in seconds
              - description: string (for free_movement, describe the movement the patient should perform freely)

            Example:
            {
              "activity_name": "Exercício de Preensão Básica",
              "patient_id": 123,
              "description": "Atividade focada em fortalecer a preensão palmar",
              "steps": [
                {"type": "grip", "gripType": "palmar", "description": "Agarre com preensão palmar"},
                {"type": "hold", "duration": 5, "description": "Mantenha por 5 segundos"},
                {"type": "release", "description": "Solte a preensão"},
                {"type": "free_movement", "description": "Movimente os dedos livremente por alguns segundos"}
              ]
            }
            """
        
        # Include conversation history for context
        recent_messages = state["messages"][-5:]  # Last 5 messages
        history_str = "\n".join([f"{msg['role']}: {msg['content']}" for msg in recent_messages])
        
        context_str = f"Patient ID: {patient_id}\nPatient Context: {json.dumps(patient_context, indent=2)}" if patient_context else f"Patient ID: {patient_id}"
        
        if existing_draft:
            context_str += f"\n\nCurrent Activity Draft: {json.dumps(existing_draft, indent=2)}"
        
        context_str += f"\n\nConversation History:\n{history_str}"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"{context_str}\n\nUser request: {last_message}"}
                ],
                response_format={"type": "json_object"},
                temperature=0.7,
            )
            
            activity_draft = json.loads(response.choices[0].message.content)

            # For modifications, preserve patient info from existing draft if no new patient mentioned
            if is_modification and existing_draft:
                # Only override if we have explicit new mentions
                original_mentions = state.get("mentioned_patients", [])
                if not original_mentions:
                    # No new patient mentioned, preserve from existing draft
                    activity_draft["patient_ids"] = existing_draft.get("patient_ids", [existing_draft.get("patient_id")])
                    activity_draft["patient_id"] = existing_draft.get("patient_id")
                    activity_draft["multiple_patients"] = existing_draft.get("multiple_patients", False)
                    print(f"Preserved patient IDs from existing draft: {activity_draft['patient_ids']}")
                else:
                    # New patient mentioned, use new mentions
                    activity_draft["patient_ids"] = target_patient_ids
                    activity_draft["multiple_patients"] = len(target_patient_ids) > 1
                    activity_draft["patient_id"] = patient_id
            else:
                # New activity - use mentioned patients
                activity_draft["patient_ids"] = target_patient_ids
                activity_draft["multiple_patients"] = len(target_patient_ids) > 1
                activity_draft["patient_id"] = patient_id

            state["activity_draft"] = activity_draft
            print(f"Activity draft {'modified' if is_modification else 'created'} for {len(activity_draft.get('patient_ids', []))} patient(s): {activity_draft.get('activity_name')}")
            
        except Exception as e:
            print(f"Error drafting activity: {e}")
            state["activity_draft"] = None
            
        return state
    
    def _confirm_create_activity(self, state: AgentState) -> AgentState:
        """
        Mark that user confirmed to create/save the activity.
        This signals the endpoint to actually save to database.
        """
        # Set flag indicating user wants to save
        state["wants_to_save"] = True
        
        # If no draft in current state, try to find it from conversation history
        # This happens when user says "criar atividade" in a follow-up message
        if not state.get("activity_draft"):
            print("No activity draft in state, searching conversation history...")
            
            # The endpoint should have stored activity_draft in metadata
            for msg in reversed(state.get("messages", [])):
                if msg.get("role") == "assistant":
                    # Check metadata for activity draft
                    metadata = msg.get("metadata")
                    if metadata and isinstance(metadata, dict):
                        draft = metadata.get("activity_draft")
                        if draft:
                            state["activity_draft"] = draft
                            print(f"Found activity draft in message metadata: {draft.get('activity_name')}")
                            break
        
        if not state.get("activity_draft"):
            print("WARNING: Confirmation requested but no activity draft found!")
        
        return state
    
    def _generate_response(self, state: AgentState) -> AgentState:
        """Generate final response to user"""
        patient_context = state.get("patient_context", {})
        activity_draft = state.get("activity_draft")
        last_message = state["messages"][-1]["content"]
        current_patient_ids = state.get("current_patient_ids", [])
        out_of_scope_message = state.get("out_of_scope_message")
        
        # If message is out of scope, return the predefined message
        if out_of_scope_message:
            state["messages"] = state["messages"] + [{
                "role": "assistant",
                "content": out_of_scope_message,
                "timestamp": datetime.now().isoformat()
            }]
            return state
        
        # Check if user wants to create activity but has no patient context
        msg_lower = last_message.lower()
        wants_activity = any(word in msg_lower for word in ["criar", "cadastrar", "atividade"])
        
        if wants_activity and not current_patient_ids and not activity_draft:
            # User wants to create activity but no patient mentioned
            assistant_message = "Para criar uma atividade, por favor mencione o paciente usando @nome_do_paciente. Por exemplo: 'Criar atividade para @João Silva'"
            
            state["messages"] = state["messages"] + [{
                "role": "assistant",
                "content": assistant_message,
                "timestamp": datetime.now().isoformat()
            }]
            
            return state
        
        # Build context for response generation
        context_parts = []
        
        if patient_context:
            context_parts.append(f"Patient Context: {json.dumps(patient_context, indent=2)}")
        
        if activity_draft:
            context_parts.append(f"Activity Draft: {json.dumps(activity_draft, indent=2)}")
        
        if current_patient_ids:
            context_parts.append(f"Current Patient IDs in context: {current_patient_ids}")
        
        context_str = "\n\n".join(context_parts) if context_parts else "No additional context"
        
        system_prompt = """You are a helpful rehabilitation activity creation assistant for therapists.
Your PRIMARY PURPOSE is to help therapists create rehabilitation activities (exercises/routines) for their patients.

IMPORTANT CONTEXT:
- You work in a rehabilitation system called RehabSense
- Therapists use you to create activities/exercises/routines for patients
- Activities consist of steps: grip (preensão), hold (manter), and release (soltar)
- You MUST understand that "atividade", "exercício", "rotina", and "treino" all mean the same thing: a rehabilitation activity

CRITICAL RULES - YOU MUST FOLLOW THESE EXACTLY:
1. NEVER invent, fabricate, or make up patient data, activities, or any information
2. ONLY use data that is explicitly provided in the Patient Context or Activity Draft
3. If no data is provided in the context, you MUST inform the user that no information was found
4. If the user wants to create activity but didn't mention a patient, ask them to mention a patient using @
5. DO NOT create example data or placeholder information
6. Be friendly and helpful, avoid technical jargon

Response guidelines:
- If you have patient information in the context, summarize it clearly
- If you have activity history in the context, present it in a readable format WITH STEPS DETAILS:
  * Show each activity with its type, status, date
  * List all steps for each activity showing:
    - type (grip/hold/release)
    - gripType ONLY for grip steps (pinch/power/tripod)
    - duration ONLY for hold steps (in seconds)
    - status (pending/success/partial/failed)
  * IMPORTANT: Do NOT show duration for grip or release steps, ONLY for hold steps
  * IMPORTANT: Do NOT show gripType for hold or release steps, ONLY for grip steps
  * Example: "Atividade de Preensão (Concluída): 1) Grip Pinça (Sucesso), 2) Hold 5s (Sucesso), 3) Release (Pendente)"
- If you drafted an activity, explain it and ask if the user wants to make modifications
- If NO context data is available, inform the user politely
- If user wants to create activity but no patient mentioned, say: "Por favor, mencione o paciente usando @ para que eu possa criar a atividade."
- Always be concise and helpful
- Use bullet points and formatting for clarity

Example responses when NO data is found:
- "Não encontrei informações sobre este paciente. Poderia mencionar outro paciente?"
- "Não há atividades cadastradas para este paciente ainda. Gostaria de criar a primeira atividade?"
- "Para criar uma atividade, por favor mencione o paciente usando @ e digite o nome dele."
"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"{context_str}\n\nUser message: {last_message}"}
                ],
                temperature=0.3,  # Lower temperature to reduce hallucination
                max_tokens=1000,
            )
            
            assistant_message = response.choices[0].message.content
            
            state["messages"] = state["messages"] + [{
                "role": "assistant",
                "content": assistant_message,
                "timestamp": datetime.now().isoformat()
            }]
            
        except Exception as e:
            print(f"Error generating response: {e}")
            state["messages"] = state["messages"] + [{
                "role": "assistant",
                "content": "Desculpe, ocorreu um erro ao processar sua solicitação. Por favor, tente novamente.",
                "timestamp": datetime.now().isoformat()
            }]
            
        return state
    
    def process_message(self, message: str, conversation_history: List[dict], mentioned_patients: List[int] = None, auth_token: str = None, current_patient_ids: List[int] = None) -> Dict[str, Any]:
        """
        Process a user message through the agent graph
        
        Args:
            message: User's message
            conversation_history: Previous messages in the conversation
            mentioned_patients: List of patient IDs mentioned with @
            auth_token: JWT authentication token for API requests
            current_patient_ids: Patient IDs from previous conversation context
            
        Returns:
            Dict containing response and updated state
        """
        initial_state = {
            "messages": conversation_history + [{
                "role": "user",
                "content": message,
                "timestamp": datetime.now().isoformat()
            }],
            "patient_context": None,
            "mentioned_patients": mentioned_patients or [],
            "current_patient_ids": current_patient_ids or [],  # Preserve context
            "activity_draft": None,
            "latest_activity_from_context": None,  # Will be extracted from conversation
            "next_action": "",
            "out_of_scope_message": None,  # For out-of-scope requests
            "wants_to_save": False,
            "db": self.db,
            "auth_token": auth_token,
        }
        
        try:
            # Run the graph
            result = self.graph.invoke(initial_state)
            
            return {
                "success": True,
                "messages": result["messages"],
                "patient_context": result.get("patient_context"),
                "activity_draft": result.get("activity_draft"),
                "mentioned_patients": result.get("mentioned_patients", []),
                "current_patient_ids": result.get("current_patient_ids", []),  # Return updated context
                "wants_to_save": result.get("wants_to_save", False),  # Return save flag
            }
            
        except KeyError as e:
            print(f"KeyError in graph routing: {e}")
            import traceback
            traceback.print_exc()
            return {
                "success": False,
                "error": f"Graph routing error: {str(e)}",
                "messages": initial_state["messages"] + [{
                    "role": "assistant",
                    "content": "Desculpe, ocorreu um erro ao processar sua mensagem. Por favor, tente novamente.",
                    "timestamp": datetime.now().isoformat()
                }]
            }
        except Exception as e:
            print(f"Error processing message: {e}")
            import traceback
            traceback.print_exc()
            return {
                "success": False,
                "error": str(e),
                "messages": initial_state["messages"] + [{
                    "role": "assistant",
                    "content": "Desculpe, ocorreu um erro ao processar sua mensagem. Por favor, tente novamente.",
                    "timestamp": datetime.now().isoformat()
                }]
            }
