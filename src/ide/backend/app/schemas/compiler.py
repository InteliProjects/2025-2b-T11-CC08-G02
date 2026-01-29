from pydantic import BaseModel, Field
from typing import Optional

class CompileRequest(BaseModel):
    """Requisição para compilar código Physio Lang"""
    source_code: str = Field(..., description="Código fonte Physio Lang (.phy)")

    class Config:
        json_schema_extra = {
            "example": {
                "source_code": 'numero forca = ler_sensor()\nse forca > 50 {\n    mostrar("Bom trabalho!")\n}'
            }
        }

class CompileResponse(BaseModel):
    """Resposta da compilação"""
    success: bool = Field(..., description="Se a compilação foi bem sucedida")
    javascript_code: Optional[str] = Field(None, description="Código JavaScript gerado")
    error: Optional[str] = Field(None, description="Mensagem de erro se falhar")
    error_line: Optional[int] = Field(None, description="Linha onde ocorreu o erro")
    ast_nodes: Optional[int] = Field(None, description="Número de instruções processadas")