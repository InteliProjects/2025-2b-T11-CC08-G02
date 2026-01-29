"""
Serviço de Análise Sintática para código Phy.

Este módulo integra o parser da linguagem Phy com o backend FastAPI,
executando análise léxica seguida de análise sintática e retornando
a árvore sintática abstrata (AST).
"""

from typing import Dict, Any, List

# Importa módulos locais de lexer e parser
from app.services.lexer_phy import obter_tokens, LexicalException
from app.services.parser_phy import (
    Parser, ParserException, 
    Programa, Declaracao, Atribuicao, Se, Para, Enquanto, 
    ChamadaFuncao, ExpressaoBinaria, ExpressaoUnaria, 
    AcessoLista, Literal, Identificador
)


def serializar_ast_node(node) -> Dict[str, Any]:
    """
    Serializa um nó da AST para um dicionário JSON-serializável.
    
    Args:
        node: Nó da árvore sintática abstrata
        
    Returns:
        Dicionário representando o nó e seus filhos
    """
    if isinstance(node, Programa):
        return {
            "tipo": "Programa",
            "instrucoes": [serializar_ast_node(inst) for inst in node.instrucoes],
            "quantidade_instrucoes": len(node.instrucoes)
        }
    
    elif isinstance(node, Declaracao):
        return {
            "tipo": "Declaracao",
            "tipo_variavel": node.tipo or "dinâmico",
            "identificador": node.identificador,
            "expressao": serializar_ast_node(node.expressao)
        }
    
    elif isinstance(node, Atribuicao):
        return {
            "tipo": "Atribuicao",
            "identificador": node.identificador,
            "expressao": serializar_ast_node(node.expressao)
        }
    
    elif isinstance(node, Se):
        resultado = {
            "tipo": "Se",
            "condicao": serializar_ast_node(node.condicao),
            "bloco_se": [serializar_ast_node(inst) for inst in node.bloco_se]
        }
        if node.bloco_senao:
            resultado["bloco_senao"] = [serializar_ast_node(inst) for inst in node.bloco_senao]
        return resultado
    
    elif isinstance(node, Para):
        return {
            "tipo": "Para",
            "variavel": node.variavel,
            "inicio": serializar_ast_node(node.inicio),
            "fim": serializar_ast_node(node.fim),
            "bloco": [serializar_ast_node(inst) for inst in node.bloco]
        }
    
    elif isinstance(node, Enquanto):
        return {
            "tipo": "Enquanto",
            "condicao": serializar_ast_node(node.condicao),
            "bloco": [serializar_ast_node(inst) for inst in node.bloco]
        }
    
    elif isinstance(node, ChamadaFuncao):
        return {
            "tipo": "ChamadaFuncao",
            "nome": node.nome,
            "argumentos": [serializar_ast_node(arg) for arg in node.argumentos]
        }
    
    elif isinstance(node, ExpressaoBinaria):
        return {
            "tipo": "ExpressaoBinaria",
            "operador": node.operador,
            "esquerda": serializar_ast_node(node.esquerda),
            "direita": serializar_ast_node(node.direita)
        }
    
    elif isinstance(node, ExpressaoUnaria):
        return {
            "tipo": "ExpressaoUnaria",
            "operador": node.operador,
            "operando": serializar_ast_node(node.operando)
        }
    
    elif isinstance(node, AcessoLista):
        return {
            "tipo": "AcessoLista",
            "identificador": node.identificador,
            "indice": serializar_ast_node(node.indice)
        }
    
    elif isinstance(node, Literal):
        return {
            "tipo": "Literal",
            "valor": node.valor,
            "tipo_literal": node.tipo
        }
    
    elif isinstance(node, Identificador):
        return {
            "tipo": "Identificador",
            "nome": node.nome
        }
    
    else:
        # Nó desconhecido
        return {
            "tipo": "Desconhecido",
            "classe": type(node).__name__
        }


def gerar_ast_textual(node, nivel=0) -> str:
    """
    Gera representação textual hierárquica da AST.
    
    Args:
        node: Nó da árvore sintática
        nivel: Nível de indentação
        
    Returns:
        String com representação textual da AST
    """
    indent = "  " * nivel
    resultado = []
    
    if isinstance(node, Programa):
        resultado.append(f"{indent}Programa:")
        for instrucao in node.instrucoes:
            resultado.append(gerar_ast_textual(instrucao, nivel + 1))
    
    elif isinstance(node, Declaracao):
        tipo_str = node.tipo if node.tipo else "dinâmico"
        resultado.append(f"{indent}Declaracao: {tipo_str} {node.identificador}")
        resultado.append(gerar_ast_textual(node.expressao, nivel + 1))
    
    elif isinstance(node, Atribuicao):
        resultado.append(f"{indent}Atribuicao: {node.identificador}")
        resultado.append(gerar_ast_textual(node.expressao, nivel + 1))
    
    elif isinstance(node, Se):
        resultado.append(f"{indent}Se:")
        resultado.append(f"{indent}  Condição:")
        resultado.append(gerar_ast_textual(node.condicao, nivel + 2))
        resultado.append(f"{indent}  Bloco Se:")
        for inst in node.bloco_se:
            resultado.append(gerar_ast_textual(inst, nivel + 2))
        if node.bloco_senao:
            resultado.append(f"{indent}  Bloco Senao:")
            for inst in node.bloco_senao:
                resultado.append(gerar_ast_textual(inst, nivel + 2))
    
    elif isinstance(node, Para):
        resultado.append(f"{indent}Para: {node.variavel}")
        resultado.append(f"{indent}  De:")
        resultado.append(gerar_ast_textual(node.inicio, nivel + 2))
        resultado.append(f"{indent}  Até:")
        resultado.append(gerar_ast_textual(node.fim, nivel + 2))
        resultado.append(f"{indent}  Bloco:")
        for inst in node.bloco:
            resultado.append(gerar_ast_textual(inst, nivel + 2))
    
    elif isinstance(node, Enquanto):
        resultado.append(f"{indent}Enquanto:")
        resultado.append(f"{indent}  Condição:")
        resultado.append(gerar_ast_textual(node.condicao, nivel + 2))
        resultado.append(f"{indent}  Bloco:")
        for inst in node.bloco:
            resultado.append(gerar_ast_textual(inst, nivel + 2))
    
    elif isinstance(node, ChamadaFuncao):
        resultado.append(f"{indent}ChamadaFuncao: {node.nome}")
        for arg in node.argumentos:
            resultado.append(gerar_ast_textual(arg, nivel + 1))
    
    elif isinstance(node, ExpressaoBinaria):
        resultado.append(f"{indent}ExpressaoBinaria: {node.operador}")
        resultado.append(gerar_ast_textual(node.esquerda, nivel + 1))
        resultado.append(gerar_ast_textual(node.direita, nivel + 1))
    
    elif isinstance(node, ExpressaoUnaria):
        resultado.append(f"{indent}ExpressaoUnaria: {node.operador}")
        resultado.append(gerar_ast_textual(node.operando, nivel + 1))
    
    elif isinstance(node, AcessoLista):
        resultado.append(f"{indent}AcessoLista: {node.identificador}")
        resultado.append(gerar_ast_textual(node.indice, nivel + 1))
    
    elif isinstance(node, Literal):
        resultado.append(f"{indent}Literal: {node.valor} ({node.tipo})")
    
    elif isinstance(node, Identificador):
        resultado.append(f"{indent}Identificador: {node.nome}")
    
    else:
        resultado.append(f"{indent}NóDesconhecido: {type(node).__name__}")
    
    return "\n".join(filter(None, resultado))


def analisar_sintatica(codigo: str) -> Dict[str, Any]:
    """
    Executa análise léxica e sintática do código Phy.
    
    Processo:
    1. Análise léxica: converte código em tokens
    2. Análise sintática: constrói AST a partir dos tokens
    3. Serializa AST para formato JSON
    
    Args:
        codigo: Código fonte Phy a ser analisado
        
    Returns:
        Dicionário com resultado da análise:
        - success: True se bem-sucedido, False se erro
        - ast: AST serializada (se sucesso)
        - ast_textual: Representação textual da AST (se sucesso)
        - token_count: Número de tokens processados (se sucesso)
        - error: Mensagem de erro (se falha)
        - error_line: Linha do erro (se falha e identificável)
        - error_type: Tipo do erro ('lexical' ou 'syntactic')
    """
    try:
        # Fase 1: Análise Léxica
        tokens = obter_tokens(codigo)
        
        # Fase 2: Análise Sintática
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Fase 3: Serialização da AST
        ast_serializada = serializar_ast_node(ast)
        ast_textual = gerar_ast_textual(ast)
        
        return {
            "success": True,
            "ast": ast_serializada,
            "ast_textual": ast_textual,
            "token_count": len(tokens),
        }
        
    except LexicalException as e:
        # Erro durante análise léxica
        erro_str = str(e)
        linha = None
        
        # Tenta extrair número da linha do erro
        if "linha" in erro_str.lower():
            import re
            match = re.search(r'linha\s+(\d+)', erro_str, re.IGNORECASE)
            if match:
                linha = int(match.group(1))
        
        return {
            "success": False,
            "error": erro_str,
            "error_line": linha,
            "error_type": "lexical"
        }
    
    except ParserException as e:
        # Erro durante análise sintática
        return {
            "success": False,
            "error": e.mensagem,
            "error_line": e.linha,
            "error_type": "syntactic"
        }
    
    except Exception as e:
        # Erro inesperado
        return {
            "success": False,
            "error": f"Erro inesperado: {str(e)}",
            "error_type": "internal"
        }
