# -*- coding: utf-8 -*-
"""
Endpoints para análise sintática de código Phy.

Fornece API REST para análise completa (léxica + sintática) de código fonte
da linguagem Phy, retornando a árvore sintática abstrata (AST).
"""

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.schemas.parser import (
    SyntacticAnalysisRequest,
    SyntacticAnalysisSuccessResponse,
    SyntacticAnalysisErrorResponse,
)
from app.services.parser import analisar_sintatica

router = APIRouter()


@router.post(
    "/analyze",
    status_code=status.HTTP_200_OK,
    summary="Analyze Phy source code (lexical + syntactic)",
    description="Performs complete analysis (lexical and syntactic) on Phy language source code, returning AST or errors",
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
                                "ast": {
                                    "tipo": "Programa",
                                    "instrucoes": [
                                        {
                                            "tipo": "Declaracao",
                                            "tipo_variavel": "numero",
                                            "identificador": "x",
                                            "expressao": {
                                                "tipo": "Literal",
                                                "valor": 10,
                                                "tipo_literal": "numero"
                                            }
                                        }
                                    ],
                                    "quantidade_instrucoes": 1
                                },
                                "ast_textual": "Programa:\n  Declaracao: numero x\n    Literal: 10 (numero)",
                                "token_count": 4,
                                "filename": "exercicio.phy"
                            }
                        },
                        "lexical_error": {
                            "summary": "Analysis with lexical error",
                            "value": {
                                "success": False,
                                "error": "String não terminada na linha 3",
                                "error_line": 3,
                                "error_type": "lexical",
                                "filename": "exercicio.phy"
                            }
                        },
                        "syntactic_error": {
                            "summary": "Analysis with syntactic error",
                            "value": {
                                "success": False,
                                "error": "Esperado 'DELIMITADOR_FECHA_BLOCO', encontrado 'EOF'",
                                "error_line": 5,
                                "error_type": "syntactic",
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
def analyze_phy_syntax(request: SyntacticAnalysisRequest) -> JSONResponse:
    """
    Analisa código fonte Phy (léxico + sintático) e retorna AST ou erros.
    
    Este endpoint é **público** (não requer autenticação) para permitir
    que terapeutas testem e validem seus códigos de atividades rapidamente.
    
    **Processo:**
    1. Recebe código fonte Phy no corpo da requisição
    2. Executa análise léxica (tokenização)
    3. Executa análise sintática (construção da AST)
    4. Retorna:
       - **Sucesso**: AST em formato JSON + representação textual
       - **Erro Léxico**: Mensagem de erro + linha (se identificável)
       - **Erro Sintático**: Mensagem de erro + linha (se identificável)
    
    **Casos de uso:**
    - Validação completa de código antes de salvar atividade
    - Visualização da estrutura sintática do programa
    - Debugging de erros de sintaxe
    - Educação sobre estrutura de programas
    
    Args:
        request: Objeto contendo o código Phy e filename opcional
    
    Returns:
        JSONResponse com resultado da análise sintática
    
    Examples:
        **Requisição de sucesso:**
        ```json
        {
            "code": "numero x = 10\\nse x > 5 {\\n  mostrar(\\"Maior!\\")\\n}",
            "filename": "condicional.phy"
        }
        ```
        
        **Resposta de sucesso:**
        ```json
        {
            "success": true,
            "ast": {
                "tipo": "Programa",
                "instrucoes": [
                    {
                        "tipo": "Declaracao",
                        "tipo_variavel": "numero",
                        "identificador": "x",
                        "expressao": {"tipo": "Literal", "valor": 10, "tipo_literal": "numero"}
                    },
                    {
                        "tipo": "Se",
                        "condicao": {
                            "tipo": "ExpressaoBinaria",
                            "operador": ">",
                            "esquerda": {"tipo": "Identificador", "nome": "x"},
                            "direita": {"tipo": "Literal", "valor": 5, "tipo_literal": "numero"}
                        },
                        "bloco_se": [
                            {
                                "tipo": "ChamadaFuncao",
                                "nome": "mostrar",
                                "argumentos": [{"tipo": "Literal", "valor": "Maior!", "tipo_literal": "texto"}]
                            }
                        ]
                    }
                ],
                "quantidade_instrucoes": 2
            },
            "ast_textual": "Programa:\\n  Declaracao: numero x\\n    Literal: 10 (numero)\\n  Se:\\n    ...",
            "token_count": 18,
            "filename": "condicional.phy"
        }
        ```
        
        **Requisição com erro sintático:**
        ```json
        {
            "code": "numero x = 10\\nse x > 5 {\\n  mostrar(\\"Faltou fechar\\")",
            "filename": "erro_sintaxe.phy"
        }
        ```
        
        **Resposta com erro:**
        ```json
        {
            "success": false,
            "error": "Esperado 'DELIMITADOR_FECHA_BLOCO', encontrado 'EOF'",
            "error_line": 3,
            "error_type": "syntactic",
            "filename": "erro_sintaxe.phy"
        }
        ```
    """
    # Executa análise sintática (que inclui análise léxica)
    result = analisar_sintatica(request.code)
    
    # Adiciona filename ao resultado se fornecido
    if request.filename:
        result["filename"] = request.filename
    
    # Retorna sempre 200 OK, mesmo com erro
    # O campo 'success' indica se houve sucesso ou erro
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content=result
    )


@router.get(
    "/health",
    status_code=status.HTTP_200_OK,
    summary="Health check for parser service",
    description="Verifies that the syntactic analyzer service is operational",
    response_model=dict
)
def parser_health_check():
    """
    Endpoint de health check para verificar se o serviço de análise sintática está funcionando.
    
    Útil para monitoramento e validação de deploy.
    
    Returns:
        dict: Status do serviço
    """
    return {
        "status": "healthy",
        "service": "Phy Syntactic Analyzer",
        "version": "1.0.0"
    }
