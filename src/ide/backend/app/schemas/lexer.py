# -*- coding: utf-8 -*-
"""
Schemas Pydantic para o analisador léxico.

Define os modelos de dados para requisições e respostas da API
de análise léxica da linguagem Phy.
"""

from typing import Optional, List, Union
from pydantic import BaseModel, Field


class TokenSchema(BaseModel):
    """
    Schema representando um token individual.
    
    Attributes:
        tipo: Tipo do token (ex: 'IDENTIFICADOR', 'NUMERO', 'OPERADOR_SOMA')
        valor: Valor literal do token
        linha: Número da linha onde o token foi encontrado
    """
    tipo: str = Field(..., description="Tipo do token")
    valor: Union[str, int, float] = Field(..., description="Valor do token")
    linha: int = Field(..., description="Linha onde o token foi encontrado", ge=1)

    class Config:
        json_schema_extra = {
            "example": {
                "tipo": "IDENTIFICADOR",
                "valor": "paciente",
                "linha": 1
            }
        }


class LexicalAnalysisRequest(BaseModel):
    """
    Schema para requisição de análise léxica.
    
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
                "code": 'nome = "Paulo"\nidade = 30\nmostrar("Olá " + nome)',
                "filename": "exercicio_preensao.phy"
            }
        }


class LexicalAnalysisSuccessResponse(BaseModel):
    """
    Schema para resposta de sucesso da análise léxica.
    
    Attributes:
        success: Sempre True para sucesso
        tokens: Lista de tokens identificados
        token_count: Número total de tokens
        filename: Nome do arquivo analisado (se fornecido)
    """
    success: bool = Field(True, description="Indica sucesso na análise")
    tokens: List[TokenSchema] = Field(..., description="Lista de tokens identificados")
    token_count: int = Field(..., description="Número total de tokens", ge=0)
    filename: Optional[str] = Field(None, description="Nome do arquivo analisado")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "tokens": [
                    {"tipo": "IDENTIFICADOR", "valor": "nome", "linha": 1},
                    {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
                    {"tipo": "TEXTO", "valor": "Paulo", "linha": 1}
                ],
                "token_count": 3,
                "filename": "exercicio_preensao.phy"
            }
        }


class LexicalAnalysisErrorResponse(BaseModel):
    """
    Schema para resposta de erro da análise léxica.
    
    Attributes:
        success: Sempre False para erro
        error: Mensagem de erro descritiva
        error_line: Linha onde ocorreu o erro (se identificável)
        filename: Nome do arquivo analisado (se fornecido)
    """
    success: bool = Field(False, description="Indica falha na análise")
    error: str = Field(..., description="Mensagem de erro")
    error_line: Optional[int] = Field(None, description="Linha do erro", ge=1)
    filename: Optional[str] = Field(None, description="Nome do arquivo analisado")

    class Config:
        json_schema_extra = {
            "example": {
                "success": False,
                "error": "String não terminada na linha 3",
                "error_line": 3,
                "filename": "exercicio_preensao.phy"
            }
        }


class LexicalAnalysisResponse(BaseModel):
    """
    Schema unificado para resposta da análise léxica.
    
    Pode representar tanto sucesso quanto erro, dependendo do valor
    do campo 'success'.
    """
    success: bool = Field(..., description="Indica se a análise foi bem-sucedida")
    tokens: Optional[List[TokenSchema]] = Field(None, description="Lista de tokens (apenas em caso de sucesso)")
    token_count: Optional[int] = Field(None, description="Número de tokens (apenas em caso de sucesso)")
    error: Optional[str] = Field(None, description="Mensagem de erro (apenas em caso de falha)")
    error_line: Optional[int] = Field(None, description="Linha do erro (apenas em caso de falha)")
    filename: Optional[str] = Field(None, description="Nome do arquivo analisado")

    class Config:
        json_schema_extra = {
            "examples": [
                {
                    "success": True,
                    "tokens": [
                        {"tipo": "IDENTIFICADOR", "valor": "forca", "linha": 1},
                        {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
                        {"tipo": "NUMERO", "valor": 42, "linha": 1}
                    ],
                    "token_count": 3,
                    "filename": "teste.phy"
                },
                {
                    "success": False,
                    "error": "Caractere não reconhecido '@' na linha 5",
                    "error_line": 5,
                    "filename": "teste.phy"
                }
            ]
        }
