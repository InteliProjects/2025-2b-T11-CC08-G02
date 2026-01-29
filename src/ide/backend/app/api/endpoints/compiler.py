from fastapi import APIRouter, HTTPException, status
from app.schemas.compiler import CompileRequest, CompileResponse
from app.services.codegen import transpilar_codigo

router = APIRouter()

@router.post(
    "/compile",
    response_model=CompileResponse,
    summary="Compila código Physio Lang para JavaScript",
    description="Recebe código fonte .phy, processa léxico/sintático e gera código JavaScript executável."
)
def compile_code(request: CompileRequest):
    """
    Compila código Physio Lang.
    
    Pipeline:
    1. Lexer (Tokenização)
    2. Parser (AST)
    3. CodeGen (JavaScript)
    """
    result = transpilar_codigo(request.source_code)
    
    if not result["success"]:
        # Retorna 200 com o success=false e erro no corpo para facilitar o frontend
        return CompileResponse(
            success=False,
            error=result["error"]
        )
        
    return CompileResponse(
        success=True,
        javascript_code=result["javascript_code"],
        ast_nodes=result["ast_nodes"]
    )