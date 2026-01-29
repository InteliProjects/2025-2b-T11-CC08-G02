"""
Activity Generator Service
Converts activity drafts from AI agents into executable PHY code
"""

from typing import Dict, Any, List


def generate_activity_from_draft(activity_draft: Dict[str, Any]) -> str:
    """
    Generate PHY code from an activity draft
    
    Args:
        activity_draft: Dictionary containing activity structure from AI
        
    Returns:
        String containing PHY code
    """
    activity_name = activity_draft.get("activity_name", "Atividade")
    description = activity_draft.get("description", "")
    steps = activity_draft.get("steps", [])
    
    # Generate PHY code header
    code_lines = [
        f"# {activity_name}",
        f"# {description}",
        "",
        "def main():",
    ]
    
    # Generate code for each step
    for i, step in enumerate(steps, 1):
        step_type = step.get("type")
        
        if step_type == "grip":
            grip_type = step.get("gripType", "pinch")
            code_lines.append(f"    grip({grip_type!r})  # {step.get('description', '')}")

        elif step_type == "hold":
            duration = step.get("duration", 5)
            code_lines.append(f"    hold({duration})  # {step.get('description', '')}")

        elif step_type == "release":
            code_lines.append(f"    release()  # {step.get('description', '')}")

        elif step_type == "free_movement":
            code_lines.append(f"    free_movement()  # {step.get('description', '')}")
    
    code_lines.append("")
    code_lines.append("if __name__ == '__main__':")
    code_lines.append("    main()")
    
    return "\n".join(code_lines)


def validate_activity_draft(activity_draft: Dict[str, Any]) -> tuple[bool, str]:
    """
    Validate an activity draft structure
    
    Args:
        activity_draft: Dictionary containing activity structure
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not activity_draft:
        return False, "Activity draft is empty"
    
    if "activity_name" not in activity_draft:
        return False, "Missing activity_name"
    
    if "patient_id" not in activity_draft:
        return False, "Missing patient_id"
    
    if "steps" not in activity_draft or not activity_draft["steps"]:
        return False, "Missing or empty steps"
    
    # Validate each step
    for i, step in enumerate(activity_draft["steps"]):
        if "type" not in step:
            return False, f"Step {i+1} is missing type"
        
        step_type = step["type"]
        
        if step_type not in ["grip", "hold", "release", "free_movement"]:
            return False, f"Step {i+1} has invalid type: {step_type}"
        
        if step_type == "grip" and "gripType" not in step:
            return False, f"Step {i+1} (grip) is missing gripType"
        
        if step_type == "hold" and "duration" not in step:
            return False, f"Step {i+1} (hold) is missing duration"
    
    return True, ""


def convert_steps_to_frontend_format(steps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Convert activity steps from AI format to frontend format
    
    Args:
        steps: List of step dictionaries from AI
        
    Returns:
        List of steps in frontend format
    """
    frontend_steps = []
    
    for i, step in enumerate(steps):
        step_type = step.get("type")
        
        frontend_step = {
            "id": f"step-{i+1}",
            "type": step_type,
            "description": step.get("description", ""),
            "completed": False,
            "status": "success"
        }
        
        if step_type == "grip":
            frontend_step["gripType"] = step.get("gripType", "pinch")
        
        elif step_type == "hold":
            frontend_step["duration"] = step.get("duration", 5)
        
        frontend_steps.append(frontend_step)
    
    return frontend_steps
