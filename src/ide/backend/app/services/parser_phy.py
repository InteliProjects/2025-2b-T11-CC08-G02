# -*- coding: utf-8 -*-
"""
Analisador Sintático (Parser) para a linguagem Physio Lang.

Este módulo implementa um parser recursivo descendente que analisa
a estrutura sintática dos tokens gerados pelo lexer e constrói
uma árvore sintática abstrata (AST).

Este código foi desenvolvido usando como inspiração o LALR Parser feito pelo usuário do github 'Wonshtrum'.
Fonte: https://github.com/Wonshtrum/ParserLALR/tree/master
"""

import sys
import os
from datetime import datetime


class No:
    """Classe base para nós da árvore sintática."""
    pass


class Programa(No):
    """Nó raiz que contém todas as instruções do programa."""
    def __init__(self, instrucoes):
        self.instrucoes = instrucoes
        self.linha = 1

    def __repr__(self):
        return f"Programa({len(self.instrucoes)} instruções)"


class Declaracao(No):
    """Nó para declaração de variável com tipo opcional."""
    def __init__(self, tipo, identificador, expressao, linha=None):
        self.tipo = tipo
        self.identificador = identificador
        self.expressao = expressao
        self.linha = linha

    def __repr__(self):
        tipo_str = self.tipo if self.tipo else "dinâmico"
        return f"Declaracao({tipo_str} {self.identificador} = {self.expressao})"


class Atribuicao(No):
    """Nó para atribuição de valor a variável existente."""
    def __init__(self, identificador, expressao, linha=None):
        self.identificador = identificador
        self.expressao = expressao
        self.linha = linha

    def __repr__(self):
        return f"Atribuicao({self.identificador} = {self.expressao})"


class Se(No):
    """Nó para estrutura condicional if/else."""
    def __init__(self, condicao, bloco_se, bloco_senao=None, linha=None):
        self.condicao = condicao
        self.bloco_se = bloco_se
        self.bloco_senao = bloco_senao
        self.linha = linha

    def __repr__(self):
        return f"Se({self.condicao})"


class Para(No):
    """Nó para laço de repetição for."""
    def __init__(self, variavel, inicio, fim, bloco, linha=None):
        self.variavel = variavel
        self.inicio = inicio
        self.fim = fim
        self.bloco = bloco
        self.linha = linha

    def __repr__(self):
        return f"Para({self.variavel} de {self.inicio} ate {self.fim})"


class Enquanto(No):
    """Nó para laço while."""
    def __init__(self, condicao, bloco, linha=None):
        self.condicao = condicao
        self.bloco = bloco
        self.linha = linha

    def __repr__(self):
        return f"Enquanto({self.condicao})"


class ChamadaFuncao(No):
    """Nó para chamada de função."""
    def __init__(self, nome, argumentos, linha=None):
        self.nome = nome
        self.argumentos = argumentos
        self.linha = linha

    def __repr__(self):
        return f"ChamadaFuncao({self.nome}, {len(self.argumentos)} args)"


class ExpressaoBinaria(No):
    """Nó para expressões binárias (operações com dois operandos)."""
    def __init__(self, esquerda, operador, direita, linha=None):
        self.esquerda = esquerda
        self.operador = operador
        self.direita = direita
        self.linha = linha

    def __repr__(self):
        return f"({self.esquerda} {self.operador} {self.direita})"


class ExpressaoUnaria(No):
    """Nó para expressões unárias (operações com um operando)."""
    def __init__(self, operador, operando, linha=None):
        self.operador = operador
        self.operando = operando
        self.linha = linha

    def __repr__(self):
        return f"({self.operador} {self.operando})"


class AcessoLista(No):
    """Nó para acesso a elemento de lista."""
    def __init__(self, identificador, indice, linha=None):
        self.identificador = identificador
        self.indice = indice
        self.linha = linha

    def __repr__(self):
        return f"{self.identificador}[{self.indice}]"


class Literal(No):
    """Nó para valores literais."""
    def __init__(self, valor, tipo, linha=None):
        self.valor = valor
        self.tipo = tipo
        self.linha = linha

    def __repr__(self):
        return f"{self.valor}"


class Identificador(No):
    """Nó para identificadores de variáveis."""
    def __init__(self, nome, linha=None):
        self.nome = nome
        self.linha = linha

    def __repr__(self):
        return f"{self.nome}"


class ParserException(Exception):
    """Exceção lançada quando ocorre um erro durante a análise sintática."""
    def __init__(self, mensagem, linha=None):
        self.mensagem = mensagem
        self.linha = linha
        super().__init__(mensagem)
    
    def __str__(self):
        if self.linha:
            return f"Erro sintático na linha {self.linha}: {self.mensagem}"
        return f"Erro sintático: {self.mensagem}"


class Parser:
    """
    Analisador sintático recursivo descendente para Physio Lang.
    
    Implementa a gramática da linguagem através de métodos recursivos
    que correspondem às regras de produção.
    """
    
    def __init__(self, tokens):
        """
        Inicializa o parser com a lista de tokens.
        
        Args:
            tokens: Lista de objetos Token do lexer.
        """
        self.tokens = tokens
        self.pos = 0
        self.token_atual = self.tokens[0] if tokens else None
    
    def erro(self, mensagem):
        """Lança uma exceção de parser com informação de linha."""
        linha = self.token_atual.linha if self.token_atual else "EOF"
        raise ParserException(mensagem, linha)
    
    def avancar(self):
        """Avança para o próximo token."""
        self.pos += 1
        if self.pos < len(self.tokens):
            self.token_atual = self.tokens[self.pos]
        else:
            self.token_atual = None
    
    def verificar(self, tipo):
        """Verifica se o token atual é do tipo esperado."""
        return self.token_atual and self.token_atual.tipo == tipo
    
    def consumir(self, tipo, mensagem_erro=None):
        """
        Consome um token do tipo esperado ou lança erro.
        
        Args:
            tipo: Tipo de token esperado.
            mensagem_erro: Mensagem customizada de erro.
        
        Returns:
            O token consumido.
        """
        if not self.verificar(tipo):
            msg = mensagem_erro or f"Esperado {tipo}, encontrado {self.token_atual.tipo if self.token_atual else 'EOF'}"
            self.erro(msg)
        token = self.token_atual
        self.avancar()
        return token
    
    def parse(self):
        """
        Inicia a análise sintática e retorna a árvore sintática.
        
        Returns:
            Um nó Programa contendo todas as instruções.
        """
        instrucoes = []
        while self.token_atual:
            instrucoes.append(self.instrucao())
        return Programa(instrucoes)
    
    def instrucao(self):
        """
        Analisa uma instrução (declaração, atribuição, estrutura de controle, etc).
        
        Gramática:
            instrucao -> declaracao | atribuicao | se | para | enquanto | chamada_funcao
        """
        # Declaração com tipo explícito
        if self.verificar("TIPO_NUMERO") or self.verificar("TIPO_TEXTO") or \
           self.verificar("TIPO_LOGICO") or self.verificar("TIPO_LISTA"):
            return self.declaracao_tipada()
        
        # Estrutura SE
        if self.verificar("PALAVRA_SE"):
            return self.estrutura_se()
        
        # Estrutura PARA
        if self.verificar("PALAVRA_PARA"):
            return self.estrutura_para()
        
        # Estrutura ENQUANTO
        if self.verificar("PALAVRA_ENQUANTO"):
            return self.estrutura_enquanto()
        
        # Funções nativas (mostrar, ler, etc)
        if self.verificar("FUNCAO_MOSTRAR") or self.verificar("FUNCAO_LER"):
            return self.chamada_funcao()
        
        # Atribuição, declaração dinâmica ou chamada de função com identificador
        if self.verificar("IDENTIFICADOR"):
            linha = self.token_atual.linha if self.token_atual else None
            identificador = self.token_atual.valor
            self.avancar()

            # Atribuição ou declaração dinâmica
            if self.verificar("OPERADOR_ATRIBUICAO"):
                self.avancar()
                expressao = self.expressao()
                # Retorna como Declaracao com tipo None (tipagem dinâmica)
                return Declaracao(None, identificador, expressao, linha)

            # Acesso a lista seguido de atribuição
            elif self.verificar("DELIMITADOR_ABRE_COLCHETE"):
                self.avancar()
                indice = self.expressao()
                self.consumir("DELIMITADOR_FECHA_COLCHETE")
                self.consumir("OPERADOR_ATRIBUICAO")
                valor = self.expressao()
                # Retorna como atribuição especial de lista
                return Atribuicao(f"{identificador}[{indice}]", valor, linha)
            
            # Chamada de função customizada
            elif self.verificar("DELIMITADOR_ABRE_PARENTESES"):
                self.pos -= 1
                self.token_atual = self.tokens[self.pos]
                return self.chamada_funcao()
            
            else:
                self.erro(f"Esperado '=' ou '(' após identificador '{identificador}'")
        
        self.erro(f"Instrução inválida começando com '{self.token_atual.tipo}'")
    
    def declaracao_tipada(self):
        """
        Analisa uma declaração de variável com tipo explícito.

        Gramática:
            declaracao_tipada -> tipo IDENTIFICADOR '=' expressao
        """
        linha = self.token_atual.linha if self.token_atual else None
        tipo = self.token_atual.valor
        self.avancar()
        identificador = self.consumir("IDENTIFICADOR").valor
        self.consumir("OPERADOR_ATRIBUICAO")
        expressao = self.expressao()
        return Declaracao(tipo, identificador, expressao, linha)
    
    def estrutura_se(self):
        """
        Analisa estrutura condicional SE/SENAO.

        Gramática:
            se -> 'se' expressao '{' instrucoes '}' ['senao' '{' instrucoes '}']
        """
        linha = self.token_atual.linha if self.token_atual else None
        self.consumir("PALAVRA_SE")
        condicao = self.expressao()
        self.consumir("DELIMITADOR_ABRE_BLOCO")
        bloco_se = self.bloco()
        self.consumir("DELIMITADOR_FECHA_BLOCO")

        bloco_senao = None
        if self.verificar("PALAVRA_SENAO"):
            self.avancar()
            self.consumir("DELIMITADOR_ABRE_BLOCO")
            bloco_senao = self.bloco()
            self.consumir("DELIMITADOR_FECHA_BLOCO")

        return Se(condicao, bloco_se, bloco_senao, linha)
    
    def estrutura_para(self):
        """
        Analisa laço PARA.

        Gramática:
            para -> 'para' IDENTIFICADOR 'de' expressao 'ate' expressao '{' instrucoes '}'
        """
        linha = self.token_atual.linha if self.token_atual else None
        self.consumir("PALAVRA_PARA")
        variavel = self.consumir("IDENTIFICADOR").valor
        self.consumir("PALAVRA_DE")
        inicio = self.expressao()
        self.consumir("PALAVRA_ATE")
        fim = self.expressao()
        self.consumir("DELIMITADOR_ABRE_BLOCO")
        bloco = self.bloco()
        self.consumir("DELIMITADOR_FECHA_BLOCO")
        return Para(variavel, inicio, fim, bloco, linha)
    
    def estrutura_enquanto(self):
        """
        Analisa laço ENQUANTO.

        Gramática:
            enquanto -> 'enquanto' expressao '{' instrucoes '}'
        """
        linha = self.token_atual.linha if self.token_atual else None
        self.consumir("PALAVRA_ENQUANTO")
        condicao = self.expressao()
        self.consumir("DELIMITADOR_ABRE_BLOCO")
        bloco = self.bloco()
        self.consumir("DELIMITADOR_FECHA_BLOCO")
        return Enquanto(condicao, bloco, linha)
    
    def bloco(self):
        """
        Analisa um bloco de instruções.
        
        Returns:
            Lista de instruções dentro do bloco.
        """
        instrucoes = []
        while not self.verificar("DELIMITADOR_FECHA_BLOCO") and self.token_atual:
            instrucoes.append(self.instrucao())
        return instrucoes
    
    def chamada_funcao(self):
        """
        Analisa chamada de função.

        Gramática:
            chamada -> IDENTIFICADOR '(' [expressao (',' expressao)*] ')'
        """
        linha = self.token_atual.linha if self.token_atual else None
        nome = self.token_atual.valor
        self.avancar()
        self.consumir("DELIMITADOR_ABRE_PARENTESES")

        argumentos = []
        if not self.verificar("DELIMITADOR_FECHA_PARENTESES"):
            argumentos.append(self.expressao())
            while self.verificar("DELIMITADOR_VIRGULA"):
                self.avancar()
                argumentos.append(self.expressao())

        self.consumir("DELIMITADOR_FECHA_PARENTESES")
        return ChamadaFuncao(nome, argumentos, linha)
    
    def expressao(self):
        """
        Analisa expressões com precedência de operadores.
        
        Gramática:
            expressao -> ou
        """
        return self.ou()
    
    def ou(self):
        """Analisa operador lógico OU."""
        esq = self.e()
        while self.verificar("OPERADOR_OU"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            dir = self.e()
            esq = ExpressaoBinaria(esq, op, dir, linha)
        return esq

    def e(self):
        """Analisa operador lógico E."""
        esq = self.relacional()
        while self.verificar("OPERADOR_E"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            dir = self.relacional()
            esq = ExpressaoBinaria(esq, op, dir, linha)
        return esq

    def relacional(self):
        """Analisa operadores relacionais (>, <, ==, etc)."""
        esq = self.aditivo()
        while self.verificar("OPERADOR_MAIOR") or self.verificar("OPERADOR_MENOR") or \
              self.verificar("OPERADOR_MAIOR_IGUAL") or self.verificar("OPERADOR_MENOR_IGUAL") or \
              self.verificar("OPERADOR_IGUAL"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            dir = self.aditivo()
            esq = ExpressaoBinaria(esq, op, dir, linha)
        return esq

    def aditivo(self):
        """Analisa operadores de adição e subtração."""
        esq = self.multiplicativo()
        while self.verificar("OPERADOR_SOMA") or self.verificar("OPERADOR_SUB"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            dir = self.multiplicativo()
            esq = ExpressaoBinaria(esq, op, dir, linha)
        return esq

    def multiplicativo(self):
        """Analisa operadores de multiplicação e divisão."""
        esq = self.unario()
        while self.verificar("OPERADOR_MUL") or self.verificar("OPERADOR_DIV"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            dir = self.unario()
            esq = ExpressaoBinaria(esq, op, dir, linha)
        return esq

    def unario(self):
        """Analisa operadores unários (negação lógica, etc)."""
        if self.verificar("OPERADOR_NAO"):
            linha = self.token_atual.linha if self.token_atual else None
            op = self.token_atual.valor
            self.avancar()
            return ExpressaoUnaria(op, self.unario(), linha)
        return self.primario()
    
    def primario(self):
        """
        Analisa expressões primárias (literais, identificadores, parênteses, etc).

        Gramática:
            primario -> NUMERO | TEXTO | VALOR_VERDADEIRO | VALOR_FALSO |
                       IDENTIFICADOR | acesso_lista | chamada_funcao | '(' expressao ')'
        """
        # Números
        if self.verificar("NUMERO"):
            linha = self.token_atual.linha if self.token_atual else None
            valor = self.token_atual.valor
            self.avancar()
            return Literal(valor, "numero", linha)

        # Strings
        if self.verificar("TEXTO"):
            linha = self.token_atual.linha if self.token_atual else None
            valor = self.token_atual.valor
            self.avancar()
            return Literal(valor, "texto", linha)

        # Booleanos
        if self.verificar("VALOR_VERDADEIRO") or self.verificar("VALOR_FALSO"):
            linha = self.token_atual.linha if self.token_atual else None
            valor = self.token_atual.valor
            self.avancar()
            return Literal(valor, "logico", linha)

        # Lista vazia
        if self.verificar("DELIMITADOR_ABRE_COLCHETE"):
            linha = self.token_atual.linha if self.token_atual else None
            self.avancar()
            self.consumir("DELIMITADOR_FECHA_COLCHETE")
            return Literal([], "lista", linha)

        # Funções nativas como expressões (ler, etc)
        if self.verificar("FUNCAO_LER") or self.verificar("FUNCAO_MOSTRAR"):
            return self.chamada_funcao()


        # Identificadores, acesso a lista ou chamada de função
        if self.verificar("IDENTIFICADOR"):
            linha = self.token_atual.linha if self.token_atual else None
            nome = self.token_atual.valor
            self.avancar()

            # Acesso a lista
            if self.verificar("DELIMITADOR_ABRE_COLCHETE"):
                self.avancar()
                indice = self.expressao()
                self.consumir("DELIMITADOR_FECHA_COLCHETE")
                return AcessoLista(nome, indice, linha)

            # Chamada de função
            elif self.verificar("DELIMITADOR_ABRE_PARENTESES"):
                self.pos -= 1
                self.token_atual = self.tokens[self.pos]
                return self.chamada_funcao()

            # Apenas identificador
            return Identificador(nome, linha)

        # Expressão entre parênteses
        if self.verificar("DELIMITADOR_ABRE_PARENTESES"):
            self.avancar()
            expr = self.expressao()
            self.consumir("DELIMITADOR_FECHA_PARENTESES")
            return expr

        self.erro(f"Expressão inválida: {self.token_atual.tipo if self.token_atual else 'EOF'}")


def imprimir_ast(no, nivel=0):
    """
    Gera a representação textual da árvore sintática de forma hierárquica.
    
    Args:
        no: Nó da árvore a ser impresso.
        nivel: Nível de indentação.
    
    Returns:
        String com a representação textual da AST.
    """
    indent = "  " * nivel
    resultado = []
    
    if isinstance(no, Programa):
        resultado.append(f"{indent}Programa:")
        for instrucao in no.instrucoes:
            resultado.append(imprimir_ast(instrucao, nivel + 1))
    
    elif isinstance(no, Declaracao):
        tipo_str = no.tipo if no.tipo else "dinâmico"
        resultado.append(f"{indent}Declaracao: {tipo_str} {no.identificador}")
        resultado.append(imprimir_ast(no.expressao, nivel + 1))
    
    elif isinstance(no, Atribuicao):
        resultado.append(f"{indent}Atribuicao: {no.identificador}")
        resultado.append(imprimir_ast(no.expressao, nivel + 1))
    
    elif isinstance(no, Se):
        resultado.append(f"{indent}Se:")
        resultado.append(f"{indent}  Condição:")
        resultado.append(imprimir_ast(no.condicao, nivel + 2))
        resultado.append(f"{indent}  Bloco Se:")
        for inst in no.bloco_se:
            resultado.append(imprimir_ast(inst, nivel + 2))
        if no.bloco_senao:
            resultado.append(f"{indent}  Bloco Senao:")
            for inst in no.bloco_senao:
                resultado.append(imprimir_ast(inst, nivel + 2))
    
    elif isinstance(no, Para):
        resultado.append(f"{indent}Para: {no.variavel}")
        resultado.append(f"{indent}  De:")
        resultado.append(imprimir_ast(no.inicio, nivel + 2))
        resultado.append(f"{indent}  Até:")
        resultado.append(imprimir_ast(no.fim, nivel + 2))
        resultado.append(f"{indent}  Bloco:")
        for inst in no.bloco:
            resultado.append(imprimir_ast(inst, nivel + 2))
    
    elif isinstance(no, Enquanto):
        resultado.append(f"{indent}Enquanto:")
        resultado.append(f"{indent}  Condição:")
        resultado.append(imprimir_ast(no.condicao, nivel + 2))
        resultado.append(f"{indent}  Bloco:")
        for inst in no.bloco:
            resultado.append(imprimir_ast(inst, nivel + 2))
    
    elif isinstance(no, ChamadaFuncao):
        resultado.append(f"{indent}ChamadaFuncao: {no.nome}")
        for arg in no.argumentos:
            resultado.append(imprimir_ast(arg, nivel + 1))
    
    elif isinstance(no, ExpressaoBinaria):
        resultado.append(f"{indent}ExpressaoBinaria: {no.operador}")
        resultado.append(imprimir_ast(no.esquerda, nivel + 1))
        resultado.append(imprimir_ast(no.direita, nivel + 1))
    
    elif isinstance(no, ExpressaoUnaria):
        resultado.append(f"{indent}ExpressaoUnaria: {no.operador}")
        resultado.append(imprimir_ast(no.operando, nivel + 1))
    
    elif isinstance(no, AcessoLista):
        resultado.append(f"{indent}AcessoLista: {no.identificador}")
        resultado.append(imprimir_ast(no.indice, nivel + 1))
    
    elif isinstance(no, Literal):
        resultado.append(f"{indent}Literal: {no.valor} ({no.tipo})")
    
    elif isinstance(no, Identificador):
        resultado.append(f"{indent}Identificador: {no.nome}")
    
    else:
        # Caso de nó desconhecido
        resultado.append(f"{indent}NóDesconhecido: {type(no).__name__}")
    
    # Filtra valores None e junta com quebras de linha
    return "\n".join(filter(None, resultado))
