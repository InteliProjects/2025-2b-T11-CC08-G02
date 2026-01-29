# -*- coding: utf-8 -*-
"""
Schemas Pydantic para o analisador sintático.

Define os modelos de dados para requisições e respostas da API
de análise sintática da linguagem Phy.
"""

from typing import Optional, Any, Dict
from pydantic import BaseModel, Field


class SyntacticAnalysisRequest(BaseModel):
    """
    Schema para requisição de análise sintática.
    
    Attributes:
        code: Código fonte Phy a ser analisado
        filename: Nome do arquivo (opcional, para referência)
    """
    code: str = Field(
        ...,
        description="Código fonte Phy a ser analisado",
        min_length=1
    )
    filename: Optional[str] = Field(
        None,
        description="Nome do arquivo (opcional)",
        max_length=255
    )

    class Config:
        json_schema_extra = {
            "example": {
                "code": 'numero x = 10\nse x > 5 {\n  mostrar("Maior que 5")\n}',
                "filename": "exercicio.phy"
            }
        }


class SyntacticAnalysisSuccessResponse(BaseModel):
    """
    Schema para resposta de sucesso da análise sintática.
    
    Attributes:
        success: Sempre True para sucesso
        ast: Árvore sintática abstrata serializada
        ast_textual: Representação textual hierárquica da AST
        token_count: Número total de tokens processados
        filename: Nome do arquivo analisado (se fornecido)
    """
    success: bool = Field(True, description="Indica sucesso na análise")
    ast: Dict[str, Any] = Field(..., description="Árvore sintática abstrata (JSON)")
    ast_textual: str = Field(..., description="Representação textual da AST")
    token_count: int = Field(..., description="Número de tokens processados", ge=0)
    filename: Optional[str] = Field(None, description="Nome do arquivo analisado")

    class Config:
        json_schema_extra = {
            "example": {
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
        }


class SyntacticAnalysisErrorResponse(BaseModel):
    """
    Schema para resposta de erro da análise sintática.
    
    Attributes:
        success: Sempre False para erro
        error: Mensagem de erro descritiva
        error_line: Linha onde o erro ocorreu (se identificável)
        error_type: Tipo do erro ('lexical', 'syntactic', ou 'internal')
        filename: Nome do arquivo analisado (se fornecido)
    """
    success: bool = Field(False, description="Indica erro na análise")
    error: str = Field(..., description="Mensagem de erro")
    error_line: Optional[int] = Field(None, description="Linha do erro", ge=1)
    error_type: str = Field(..., description="Tipo do erro: 'lexical', 'syntactic' ou 'internal'")
    filename: Optional[str] = Field(None, description="Nome do arquivo analisado")

    class Config:
        json_schema_extra = {
            "example": {
                "success": False,
                "error": "Esperado 'DELIMITADOR_FECHA_BLOCO', encontrado 'EOF'",
                "error_line": 3,
                "error_type": "syntactic",
                "filename": "exercicio.phy"
            }
        }


class SyntacticAnalysisResponse(BaseModel):
    """
    Schema de união para resposta da análise sintática.
    Pode ser sucesso ou erro, dependendo do campo 'success'.
    """
    pass
