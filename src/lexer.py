# -*- coding: utf-8 -*-
"""
Analisador Léxico (Lexer) para a linguagem Phy.

Este módulo implementa um analisador léxico que converte código fonte
em uma sequência de tokens, identificando palavras reservadas, operadores,
delimitadores, literais e identificadores.
"""

import sys
import os
from datetime import datetime

class Token:
    """
    Representa um token identificado pelo analisador léxico.
    
    Attributes:
        tipo (str): O tipo do token (ex: 'IDENTIFICADOR', 'NUMERO', 'OPERADOR_ARITMETICO').
        valor: O valor literal do token (pode ser str, int, float).
        linha (int): O número da linha onde o token foi encontrado no código fonte.
    """
    
    def __init__(self, tipo, valor, linha):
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


class LexicalException(Exception):
    """
    Exceção lançada quando ocorre um erro durante a análise léxica.
    
    Utilizada para reportar erros como caracteres não reconhecidos,
    strings não terminadas ou números malformados.
    """
    pass


def obter_tokens(codigo):
    """
    Analisa o código fonte e retorna uma lista de tokens.
    
    O analisador percorre o código caractere por caractere, identificando:
    - Palavras reservadas (se, enquanto, para, etc.)
    - Tipos de dados (numero, texto, logico, lista)
    - Operadores aritméticos (+, -, *, /, %)
    - Operadores relacionais (>, <, >=, <=, ==)
    - Operadores lógicos (e, ou, nao)
    - Delimitadores ({}, (), [], ,)
    - Literais (números, strings, verdadeiro, falso)
    - Identificadores (nomes de variáveis)
    - Comentários (ignorados, iniciados com //)
    - Funções nativas (procedimentos e funções)
    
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
    lista = []              # Armazena tokens produzidos
    linha_atual = 1         # Controle da linha atual para mensagens de erro
    tamanho = len(codigo)   # Tamanho total do código fonte
    pos = 0                 # Ponteiro da posição atual no texto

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
        "e": "OPERADOR_E",
        "ou": "OPERADOR_OU",
        "nao": "OPERADOR_NAO",
        # Procedimentos (não retornam valores)
        "mostrar": "PROCEDIMENTO_MOSTRAR",
        "adicionar": "PROCEDIMENTO_ADICIONAR",
        "remover": "PROCEDIMENTO_REMOVER",
        "esperar": "PROCEDIMENTO_ESPERAR",
        "iniciar_rotina": "PROCEDIMENTO_INICIAR_ROTINA",
        "registrar_dado": "PROCEDIMENTO_REGISTRAR_DADO",
        "gerar_relatorio": "PROCEDIMENTO_GERAR_RELATORIO",
        # Funções (retornam valores)
        "ler": "FUNCAO_LER",
        "tamanho": "FUNCAO_TAMANHO",
        "ler_sensor": "FUNCAO_LER_SENSOR"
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
        "+": "OPERADOR_ARITMETICO",
        "-": "OPERADOR_ARITMETICO",
        "*": "OPERADOR_ARITMETICO",
        "/": "OPERADOR_ARITMETICO",
        "%": "OPERADOR_ARITMETICO",
        ">": "OPERADOR_RELACIONAL",
        "<": "OPERADOR_RELACIONAL",
        ">=": "OPERADOR_RELACIONAL",
        "<=": "OPERADOR_RELACIONAL",
        "==": "OPERADOR_RELACIONAL",       
        "!=": "OPERADOR_RELACIONAL",
        "//": "DELIMITADOR_COMENTARIO"
    }

    while pos < tamanho:
        # Caractere atual sendo analisado
        c = codigo[pos]

        # Ignora espaços em branco e conta novas linhas
        if c.isspace():
            if c == '\n':
                linha_atual += 1
            pos += 1
            continue

        # Verifica operadores compostos (>=, <=, ==) e comentários (//)
        # Essa verificação deve ocorrer antes de verificar símbolos simples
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
        # Continua consumindo caracteres até encontrar a aspa de fechamento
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
        # Permite apenas um ponto decimal, levantando erro quando há mais de um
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
        # Identificadores podem conter letras, números e sublinhado após o primeiro caractere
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


def ler_codigo(arq):
    """
    Lê o conteúdo de um arquivo de código fonte.
    
    Args:
        arq (str): Caminho do arquivo a ser lido.
    
    Returns:
        str: Conteúdo completo do arquivo.
    
    Raises:
        FileNotFoundError: Se o arquivo não existir.
        IOError: Se houver erro na leitura do arquivo.
    """
    codigo = ""
    with open(arq, "r", encoding="utf-8") as f:
        codigo = f.read()
    return codigo

# ============= LÓGICA DE LOGGING =============

def setup_logging():
    """Garante a existência do diretório de logs e retorna os caminhos utilizados."""
    log_dir = "testes/logs_execucao"
    os.makedirs(log_dir, exist_ok=True)
    
    return {
        "tokens": os.path.join(log_dir, "tokens.txt"),
        "erros": os.path.join(log_dir, "erros.txt"),
        "execucoes": os.path.join(log_dir, "execucoes.txt")
    }

def log_execucao(log_files, nome_arquivo, status, detalhes=""):
    """Registra em arquivo o resultado geral da execução do lexer."""
    timestamp = datetime.now().isoformat()
    log_line = f"[{timestamp}] Arquivo: {nome_arquivo} | Status: {status} | Detalhes: {detalhes}\n"
    
    with open(log_files["execucoes"], "a", encoding="utf-8") as f:
        f.write(log_line)

def log_tokens(log_files, nome_arquivo, tokens):
    """Armazena todos os tokens gerados para auditoria e depuração."""
    timestamp = datetime.now().isoformat()
    
    with open(log_files["tokens"], "a", encoding="utf-8") as f:
        f.write(f"--- Análise de SUCESSO: {nome_arquivo} ({timestamp}) ---\n")
        for token in tokens:
            f.write(f"{token}\n")
        f.write("="*80 + "\n\n")

def log_erro(log_files, nome_arquivo, erro):
    """Registra erros léxicos encontrados durante a análise."""
    timestamp = datetime.now().isoformat()
    
    with open(log_files["erros"], "a", encoding="utf-8") as f:
        f.write(f"--- Análise com ERRO: {nome_arquivo} ({timestamp}) ---\n")
        f.write(f"Erro: {erro}\n")
        f.write("="*80 + "\n\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Erro: Forneça o nome do arquivo .phy como argumento.")
        print("Exemplo: python lexer.py ex1_correto.phy")
        sys.exit(1)

    nome_arquivo = sys.argv[1]
    log_files = setup_logging()

    try:
        codigo = ler_codigo(nome_arquivo)          # Carrega o código fonte
        tokens = obter_tokens(codigo)              # Executa análise léxica
        
        log_tokens(log_files, nome_arquivo, tokens)
        log_execucao(log_files, nome_arquivo, "SUCESSO", f"{len(tokens)} tokens gerados.")
        
        print(f"SUCESSO: Análise de '{nome_arquivo}' concluída.")
        print(f"Tokens salvos em: {log_files['tokens']}")
        print(f"Registro salvo em: {log_files['execucoes']}")

    except LexicalException as e:
        log_erro(log_files, nome_arquivo, str(e))
        log_execucao(log_files, nome_arquivo, "ERRO LÉXICO", str(e))
        
        print(f"ERRO LÉXICO: Falha na análise de '{nome_arquivo}'.")
        print(f"Erro salvo em: {log_files['erros']}")
        print(f"Registro salvo em: {log_files['execucoes']}")
    
    except FileNotFoundError:
        erro_msg = f"Arquivo de entrada '{nome_arquivo}' não encontrado."
        log_erro(log_files, nome_arquivo, erro_msg)
        log_execucao(log_files, nome_arquivo, "ERRO DE SISTEMA", erro_msg)
        
        print(f"ERRO: {erro_msg}")
        print(f"Erro salvo em: {log_files['erros']}")

    except Exception as e:
        erro_msg = f"Erro inesperado: {str(e)}"
        log_erro(log_files, nome_arquivo, erro_msg)
        log_execucao(log_files, nome_arquivo, "ERRO INESPERADO", erro_msg)
        
        print(f"ERRO INESPERADO: {erro_msg}")
        print(f"Erro salvo em: {log_files['erros']}")
