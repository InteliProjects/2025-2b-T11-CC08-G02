# -*- coding: utf-8 -*-
"""
Endpoints para análise léxica de código Phy.

Fornece API REST para submissão e análise de código fonte
da linguagem Phy, retornando tokens identificados ou erros léxicos.
"""

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.schemas.lexer import (
    LexicalAnalysisRequest,
    LexicalAnalysisResponse,
)
from app.services.lexer import analyze_code

router = APIRouter()


@router.post(
    "/analyze",
    response_model=LexicalAnalysisResponse,
    status_code=status.HTTP_200_OK,
    summary="Analyze Phy source code",
    description="Performs lexical analysis on Phy language source code, returning tokens or errors",
    responses={
        200: {
            "description": "Analysis completed (can be success or error)",
            "content": {
                "application/json": {
                    "examples": {
                        "success": {
                            "summary": "Successful analysis",
                            "value": {
                                "success": True,
                                "tokens": [
                                    {"tipo": "IDENTIFICADOR", "valor": "nome", "linha": 1},
                                    {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
                                    {"tipo": "TEXTO", "valor": "Paulo", "linha": 1}
                                ],
                                "token_count": 3,
                                "filename": "exercicio.phy"
                            }
                        },
                        "error": {
                            "summary": "Analysis with lexical error",
                            "value": {
                                "success": False,
                                "error": "String não terminada na linha 3",
                                "error_line": 3,
                                "filename": "exercicio.phy"
                            }
                        }
                    }
                }
            }
        },
        400: {
            "description": "Bad request - invalid input"
        }
    }
)
def analyze_phy_code(request: LexicalAnalysisRequest) -> JSONResponse:
    """
    Analisa código fonte Phy e retorna tokens ou erros léxicos.
    
    Este endpoint é **público** (não requer autenticação) para permitir
    que terapeutas testem e validem seus códigos de atividades rapidamente.
    
    **Processo:**
    1. Recebe código fonte Phy no corpo da requisição
    2. Executa análise léxica usando o lexer da linguagem Phy
    3. Retorna:
       - **Sucesso**: Lista de tokens identificados + contagem
       - **Erro**: Mensagem de erro + linha onde ocorreu (se identificável)
    
    **Casos de uso:**
    - Validação de código gerado pela IDE antes de executar
    - Feedback em tempo real durante edição de código
    - Debugging de atividades terapêuticas programadas
    - Ensino de programação para terapeutas (visualizar tokens)
    
    Args:
        request: Objeto contendo o código Phy e filename opcional
    
    Returns:
        JSONResponse com resultado da análise léxica
    
    Examples:
        **Requisição de sucesso:**
        ```json
        {
            "code": "nome = \\"Roberto\\"\\nidade = 47\\nmostrar(\\"Bem-vindo!\\")",
            "filename": "avaliacao_preensao.phy"
        }
        ```
        
        **Resposta de sucesso:**
        ```json
        {
            "success": true,
            "tokens": [
                {"tipo": "IDENTIFICADOR", "valor": "nome", "linha": 1},
                {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
                {"tipo": "TEXTO", "valor": "Roberto", "linha": 1},
                {"tipo": "IDENTIFICADOR", "valor": "idade", "linha": 2},
                {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 2},
                {"tipo": "NUMERO", "valor": 47, "linha": 2},
                {"tipo": "FUNCAO_MOSTRAR", "valor": "mostrar", "linha": 3},
                {"tipo": "DELIMITADOR_ABRE_PARENTESES", "valor": "(", "linha": 3},
                {"tipo": "TEXTO", "valor": "Bem-vindo!", "linha": 3},
                {"tipo": "DELIMITADOR_FECHA_PARENTESES", "valor": ")", "linha": 3}
            ],
            "token_count": 10,
            "filename": "avaliacao_preensao.phy"
        }
        ```
        
        **Requisição com erro:**
        ```json
        {
            "code": "texto msg = \\"Hello\\nidade = 30",
            "filename": "teste_erro.phy"
        }
        ```
        
        **Resposta com erro:**
        ```json
        {
            "success": false,
            "error": "String não terminada na linha 1",
            "error_line": 1,
            "filename": "teste_erro.phy"
        }
        ```
    """
    # Executa análise léxica
    result = analyze_code(request.code)
    
    # Adiciona filename ao resultado se fornecido
    if request.filename:
        result["filename"] = request.filename
    
    # Retorna sempre 200 OK, mesmo com erro léxico
    # O campo 'success' indica se houve sucesso ou erro
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=result
    )


@router.get(
    "/health",
    status_code=status.HTTP_200_OK,
    summary="Health check for lexer service",
    description="Verifies that the lexical analyzer service is operational",
    response_model=dict
)
def lexer_health_check():
    """
    Endpoint de health check para verificar se o serviço de análise léxica está funcionando.
    
    Útil para monitoramento e validação de deploy.
    
    Returns:
        dict: Status do serviço
    """
    return {
        "status": "healthy",
        "service": "Phy Lexical Analyzer",
        "version": "1.0.0"
    }
