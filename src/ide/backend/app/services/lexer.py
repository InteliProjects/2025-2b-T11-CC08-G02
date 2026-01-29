# -*- coding: utf-8 -*-
"""
Analisador Léxico (Lexer) para a linguagem Phy.

Este módulo implementa um analisador léxico que converte código fonte
em uma sequência de tokens, identificando palavras reservadas, operadores,
delimitadores, literais e identificadores.
"""

from typing import List, Dict, Any, Union


class Token:
    """
    Representa um token identificado pelo analisador léxico.
    
    Attributes:
        tipo (str): O tipo do token (ex: 'IDENTIFICADOR', 'NUMERO', 'OPERADOR_SOMA').
        valor: O valor literal do token (pode ser str, int, float).
        linha (int): O número da linha onde o token foi encontrado no código fonte.
    """
    
    def __init__(self, tipo: str, valor: Union[str, int, float], linha: int):
        """
        Inicializa um novo token.
        
        Args:
            tipo (str): O tipo do token.
            valor: O valor do token.
            linha (int): O número da linha do token.
        """
        self.tipo = tipo
        self.valor = valor
        self.linha = linha
    
    def __repr__(self):
        """
        Retorna uma representação em string do token.
        
        Returns:
            str: Representação no formato '(tipo valor linha)'.
        """
        return f"({self.tipo} {self.valor} {self.linha})"
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Converte o token para um dicionário.
        
        Returns:
            dict: Dicionário com tipo, valor e linha do token.
        """
        return {
            "tipo": self.tipo,
            "valor": self.valor,
            "linha": self.linha
        }


class LexicalException(Exception):
    """
    Exceção lançada quando ocorre um erro durante a análise léxica.
    
    Utilizada para reportar erros como caracteres não reconhecidos,
    strings não terminadas ou números malformados.
    """
    pass


def obter_tokens(codigo: str) -> List[Token]:
    """
    Analisa o código fonte e retorna uma lista de tokens.
    
    O analisador percorre o código caractere por caractere, identificando:
    - Palavras reservadas (se, enquanto, para, etc.)
    - Tipos de dados (numero, texto, logico, lista)
    - Operadores aritméticos (+, -, *, /)
    - Operadores relacionais (>, <, >=, <=, ==)
    - Operadores lógicos (e, ou, nao)
    - Delimitadores ({}, (), [], ,)
    - Literais (números, strings, verdadeiro, falso)
    - Identificadores (nomes de variáveis)
    - Comentários (ignorados, iniciados com //)
    
    Args:
        codigo (str): O código fonte a ser analisado.
    
    Returns:
        list[Token]: Lista de tokens extraídos do código.
    
    Raises:
        LexicalException: Se encontrar caracteres inválidos, strings não terminadas
                         ou números malformados.
    
    Examples:
        >>> obter_tokens('numero x = 10')
        [(TIPO_NUMERO numero 1), (IDENTIFICADOR x 1), (OPERADOR_ATRIBUICAO = 1), (NUMERO 10 1)]
    """
    lista = []
    linha_atual = 1
    tamanho = len(codigo)
    pos = 0

    # Palavras reservadas da linguagem Phy
    palavras_reservadas = {
        "numero": "TIPO_NUMERO",
        "texto": "TIPO_TEXTO",
        "logico": "TIPO_LOGICO",
        "lista": "TIPO_LISTA",
        "verdadeiro": "VALOR_VERDADEIRO",
        "falso": "VALOR_FALSO",
        "se": "PALAVRA_SE",
        "senao": "PALAVRA_SENAO",
        "para": "PALAVRA_PARA",
        "enquanto": "PALAVRA_ENQUANTO",
        "de": "PALAVRA_DE",
        "ate": "PALAVRA_ATE",
        "mostrar": "FUNCAO_MOSTRAR",
        "ler": "FUNCAO_LER",
        "e": "OPERADOR_E",
        "ou": "OPERADOR_OU",
        "nao": "OPERADOR_NAO"
    }

    # Símbolos e operadores da linguagem
    simbolos = {
        "{": "DELIMITADOR_ABRE_BLOCO",
        "}": "DELIMITADOR_FECHA_BLOCO",
        "(": "DELIMITADOR_ABRE_PARENTESES",
        ")": "DELIMITADOR_FECHA_PARENTESES",
        "[": "DELIMITADOR_ABRE_COLCHETE",
        "]": "DELIMITADOR_FECHA_COLCHETE",
        ",": "DELIMITADOR_VIRGULA",
        "=": "OPERADOR_ATRIBUICAO",
        "+": "OPERADOR_SOMA",
        "-": "OPERADOR_SUB",
        "*": "OPERADOR_MUL",
        "/": "OPERADOR_DIV",
        ">": "OPERADOR_MAIOR",
        "<": "OPERADOR_MENOR",
        ">=": "OPERADOR_MAIOR_IGUAL",
        "<=": "OPERADOR_MENOR_IGUAL",
        "==": "OPERADOR_IGUAL",
        "//": "DELIMITADOR_COMENTARIO"
    }

    while pos < tamanho:
        c = codigo[pos]

        # Ignora espaços em branco e conta novas linhas
        if c.isspace():
            if c == '\n':
                linha_atual += 1
            pos += 1
            continue

        # Verifica operadores compostos (>=, <=, ==) e comentários (//)
        if pos + 1 < tamanho:
            dois_chars = codigo[pos:pos+2]
            if dois_chars in simbolos:
                if dois_chars == '//':
                    # Ignora comentários até o fim da linha
                    while pos < tamanho and codigo[pos] != '\n':
                        pos += 1
                    continue
                lista.append(Token(simbolos[dois_chars], dois_chars, linha_atual))
                pos += 2
                continue

        # Reconhece literais de string (delimitados por aspas duplas)
        if c == '"':
            pos += 1
            string = ''
            while pos < tamanho and codigo[pos] != '"':
                if codigo[pos] == '\n':
                    raise LexicalException(f"String não terminada na linha {linha_atual}")
                string += codigo[pos]
                pos += 1
            if pos >= tamanho:
                raise LexicalException(f"String não terminada na linha {linha_atual}")
            pos += 1
            lista.append(Token("TEXTO", string, linha_atual))
            continue

        # Reconhece literais numéricos (inteiros e floats)
        if c.isdigit():
            num = ''
            ponto = False
            while pos < tamanho and (codigo[pos].isdigit() or codigo[pos] == '.'):
                if codigo[pos] == '.':
                    if ponto:
                        raise LexicalException(f"Número malformado na linha {linha_atual}")
                    ponto = True
                num += codigo[pos]
                pos += 1
            lista.append(Token("NUMERO", float(num) if '.' in num else int(num), linha_atual))
            continue

        # Reconhece identificadores e palavras reservadas
        if c.isalpha() or c == '_':
            lexema = ''
            while pos < tamanho and (codigo[pos].isalnum() or codigo[pos] == '_'):
                lexema += codigo[pos]
                pos += 1
            if lexema in palavras_reservadas:
                lista.append(Token(palavras_reservadas[lexema], lexema, linha_atual))
            else:
                lista.append(Token("IDENTIFICADOR", lexema, linha_atual))
            continue

        # Reconhece símbolos simples (operadores e delimitadores)
        if c in simbolos:
            lista.append(Token(simbolos[c], c, linha_atual))
            pos += 1
            continue

        # Caractere não reconhecido - erro léxico
        raise LexicalException(f"Caractere não reconhecido '{c}' na linha {linha_atual}")

    return lista


def analyze_code(codigo: str) -> Dict[str, Any]:
    """
    Analisa código Phy e retorna resultado estruturado.
    
    Esta é a função principal que deve ser chamada pela API para analisar
    código fonte da linguagem Phy.
    
    Args:
        codigo (str): Código fonte Phy a ser analisado.
    
    Returns:
        dict: Dicionário contendo:
            - success (bool): Se a análise foi bem-sucedida
            - tokens (list): Lista de tokens encontrados (se sucesso)
            - error (str): Mensagem de erro (se falha)
            - error_line (int): Linha onde ocorreu o erro (se falha)
    
    Examples:
        >>> analyze_code("numero x = 10")
        {
            "success": True,
            "tokens": [
                {"tipo": "TIPO_NUMERO", "valor": "numero", "linha": 1},
                {"tipo": "IDENTIFICADOR", "valor": "x", "linha": 1},
                {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
                {"tipo": "NUMERO", "valor": 10, "linha": 1}
            ],
            "token_count": 4
        }
        
        >>> analyze_code('texto nome = "João')
        {
            "success": False,
            "error": "String não terminada na linha 1",
            "error_line": 1
        }
    """
    try:
        tokens = obter_tokens(codigo)
        return {
            "success": True,
            "tokens": [token.to_dict() for token in tokens],
            "token_count": len(tokens)
        }
    except LexicalException as e:
        error_message = str(e)
        # Tentar extrair número da linha do erro
        error_line = None
        if "linha" in error_message:
            try:
                # Pega o número após "linha"
                parts = error_message.split("linha")
                if len(parts) > 1:
                    error_line = int(parts[1].strip().split()[0])
            except (ValueError, IndexError):
                pass
        
        return {
            "success": False,
            "error": error_message,
            "error_line": error_line
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Erro inesperado: {str(e)}",
            "error_line": None
        }
