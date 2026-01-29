"""
Physio Lang Code Generator Service

Generates Physio Lang (.phy) source code for therapeutic activities
using OpenAI GPT-4o-mini based on activity configuration and steps.
"""

from typing import List, Dict, Any, Optional
from openai import OpenAI
from config.settings import settings
import json


class PhyCodeGenerator:
    """
    AI-powered generator for Physio Lang source code.
    Uses GPT-4o-mini to create optimized, readable .phy code.
    """
    
    def __init__(self):
        """Initialize OpenAI client"""
        if settings.OPENAI_API_KEY:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            raise ValueError("OPENAI_API_KEY not configured in settings")
    
    def generate_from_activity(
        self,
        activity_name: str,
        patient_name: Optional[str],
        steps: List[Dict[str, Any]],
        activity_type: str = "grip_exercise"
    ) -> str:
        """
        Generate Physio Lang source code for an activity.
        
        Args:
            activity_name: Name of the therapeutic activity
            patient_name: Name of the patient (optional)
            steps: List of activity steps with type, grip, duration, etc.
            activity_type: Type of activity for context
            
        Returns:
            Complete Physio Lang (.phy) source code
        """
        
        # Build prompt with Physio Lang documentation context
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(activity_name, patient_name, steps, activity_type)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,  # Low temperature for consistent, predictable code
                max_tokens=2000,
            )
            
            generated_code = response.choices[0].message.content
            
            # Clean up code if needed (remove markdown code blocks)
            if generated_code.startswith("```"):
                lines = generated_code.split("\n")
                # Remove first line (```phy or similar) and last line (```)
                generated_code = "\n".join(lines[1:-1])
            
            return generated_code.strip()
            
        except Exception as e:
            print(f"Error generating Physio Lang code: {e}")
            # Fallback to template-based generation
            return self._generate_template_code(activity_name, patient_name, steps)
    
    def _build_system_prompt(self) -> str:
        """Build comprehensive system prompt with Physio Lang specifications"""
        return """You are an expert Physio Lang code generator. Physio Lang is a domain-specific language for rehabilitation therapy.

**LANGUAGE SPECIFICATION:**

**Keywords and Syntax:**
- Variable declaration: automatic (no var/let needed)
- Types: numero, texto, logico, lista
- Conditionals: se { } senao { }
- Loops: para variable de start ate end { }, enquanto condition { }
- Blocks: opened with { and closed with }
- Strings: delimited by double quotes "text"
- Comments: // single line
- Operators: +, -, *, /, ==, >, <, >=, <=, e (and), ou (or), nao (not)

**Built-in Functions:**
- mostrar(texto) - Display text/values
- ler() - Read user input (returns texto)
- tamanho(lista) - Get list length (returns numero)
- adicionar(lista, valor) - Add value to list
- remover(lista, posicao) - Remove value at position
- esperar(segundos) - Pause execution (numero)
- iniciar_rotina(nome, duracao) - Start therapy routine (texto, numero)
- ler_sensor(tipo) - Read sensor value (texto) returns numero
- registrar_dado(sensor, valor) - Register sensor data (texto, numero)
- gerar_relatorio(paciente) - Generate report (texto)

**GRIP TYPES (for context):**
- pinch - Pinça (dedos)
- power - Preensão de força
- lateral - Preensão lateral
- palmar - Preensão palmar
- tripod - Preensão tripod
- pulp - Preensão em polpa

**STEP TYPES:**
- grip - Patient performs a specific grip type
- hold - Patient holds the grip for a duration
- release - Patient releases the grip
- free_movement - Patient performs a free movement as indicated by therapist (no specific grip required)

**CODE GENERATION RULES:**
1. Always start with descriptive comments
2. Use meaningful Portuguese variable names
3. Initialize routine with iniciar_rotina()
4. Use loops (para) for repetitions (typically 1 ate 3)
5. Show user-friendly messages with mostrar()
6. Read sensor data with ler_sensor("pressao")
7. Register all measurements with registrar_dado()
8. End with gerar_relatorio()
9. Add waiting times with esperar() between steps
10. Keep code clean, readable, and well-commented

**EXAMPLE STRUCTURE:**
```phy
// Activity header
nome_atividade = "Exercise Name"
paciente = "Patient Name"
repeticoes = 0

iniciar_rotina(nome_atividade, 60)
mostrar("Starting activity...")

para i de 1 ate 3 {
    mostrar("Repetition " + i)
    // Step 1: Grip
    mostrar("Perform grip: palmar")
    forca = ler_sensor("pressao")
    registrar_dado("grip_palmar", forca)
    
    // Step 2: Hold
    para t de 1 ate 5 {
        forca = ler_sensor("pressao")
        mostrar("Time: " + t + "s")
        esperar(1)
    }
    
    // Step 3: Release
    mostrar("Release grip")
    esperar(2)
}

gerar_relatorio(paciente)
```

Generate clean, efficient, and correct Physio Lang code following these specifications EXACTLY."""

    def _build_user_prompt(
        self,
        activity_name: str,
        patient_name: Optional[str],
        steps: List[Dict[str, Any]],
        activity_type: str
    ) -> str:
        """Build user prompt with activity details"""
        
        steps_description = []
        for idx, step in enumerate(steps, 1):
            step_type = step.get("type", "unknown")
            grip_type = step.get("gripType", "")
            duration = step.get("duration", 0)
            description = step.get("description", "")
            
            step_desc = f"Step {idx}: "
            if step_type == "grip":
                step_desc += f"Perform grip - Type: {grip_type}"
            elif step_type == "hold":
                step_desc += f"Hold position for {duration} seconds"
            elif step_type == "release":
                step_desc += "Release grip"
            elif step_type == "free_movement":
                step_desc += f"Free movement - {description or 'Execute free movement as indicated by therapist'}"

            if description and step_type != "free_movement":
                step_desc += f" ({description})"

            steps_description.append(step_desc)
        
        prompt = f"""Generate complete Physio Lang (.phy) source code for this therapeutic activity:

**Activity Name:** {activity_name}
**Patient:** {patient_name or "Not specified"}
**Activity Type:** {activity_type}

**Steps to implement:**
{chr(10).join(steps_description)}

**Requirements:**
- Use 3 repetitions (para i de 1 ate 3)
- Add descriptive comments in Portuguese
- Include user feedback messages
- Read sensors for each grip step
- Register all data measurements
- Add appropriate waiting times
- Generate final report

Generate ONLY the Physio Lang code, no explanations or markdown."""
        
        return prompt
    
    def _generate_template_code(
        self,
        activity_name: str,
        patient_name: Optional[str],
        steps: List[Dict[str, Any]]
    ) -> str:
        """
        Fallback: Generate code using template-based approach.
        Used when AI generation fails.
        """
        lines = []
        
        # Header
        lines.append("// Código gerado automaticamente")
        lines.append(f"// Atividade: {activity_name}")
        if patient_name:
            lines.append(f"// Paciente: {patient_name}")
        lines.append("")
        
        # Variables
        lines.append("// Variáveis da atividade")
        lines.append(f'nome_atividade = "{activity_name}"')
        if patient_name:
            lines.append(f'paciente = "{patient_name}"')
        lines.append("repeticoes = 0")
        lines.append("forca_total = 0")
        lines.append("")
        
        # Calculate duration
        total_duration = sum(step.get("duration", 3) for step in steps) * 3 + 10
        
        # Start routine
        lines.append("iniciar_rotina(nome_atividade, " + str(total_duration) + ")")
        lines.append('mostrar("Iniciando atividade...")')
        lines.append("esperar(2)")
        lines.append("")
        
        # Main loop
        lines.append("para i de 1 ate 3 {")
        lines.append('    mostrar("Repetição " + i)')
        lines.append("    repeticoes = repeticoes + 1")
        lines.append("")
        
        # Generate step code
        for idx, step in enumerate(steps, 1):
            step_type = step.get("type", "grip")
            grip_type = step.get("gripType", "palmar")
            duration = step.get("duration", 5)
            
            lines.append(f"    // Passo {idx}")
            
            if step_type == "grip":
                lines.append(f'    mostrar("Realize preensão: {grip_type}")')
                lines.append('    forca = ler_sensor("pressao")')
                lines.append(f'    registrar_dado("preensao_{grip_type}", forca)')
                lines.append('    mostrar("Força: " + forca)')

            elif step_type == "hold":
                lines.append(f'    mostrar("Mantenha por {duration} segundos")')
                lines.append(f"    para t de 1 ate {duration} {{")
                lines.append('        forca = ler_sensor("pressao")')
                lines.append('        registrar_dado("manutencao", forca)')
                lines.append('        esperar(1)')
                lines.append("    }")

            elif step_type == "release":
                lines.append('    mostrar("Solte a preensão")')
                lines.append("    esperar(1)")

            elif step_type == "free_movement":
                description = step.get("description", "Execute o movimento livre")
                lines.append(f'    mostrar("Movimento Livre: {description}")')
                lines.append('    mostrar("Realize o movimento indicado pelo terapeuta")')
                lines.append("    esperar(3)")
                lines.append('    forca = ler_sensor("pressao")')
                lines.append('    registrar_dado("movimento_livre", forca)')
                lines.append('    mostrar("Movimento registrado")')

            lines.append("")
        
        lines.append("}")
        lines.append("")
        
        # Report
        lines.append("// Relatório final")
        lines.append('mostrar("Atividade concluída!")')
        if patient_name:
            lines.append("gerar_relatorio(paciente)")
        else:
            lines.append("gerar_relatorio(nome_atividade)")
        
        return "\n".join(lines)


# Singleton instance
_generator_instance = None


def get_phy_code_generator() -> PhyCodeGenerator:
    """Get or create PhyCodeGenerator singleton instance"""
    global _generator_instance
    if _generator_instance is None:
        _generator_instance = PhyCodeGenerator()
    return _generator_instance
