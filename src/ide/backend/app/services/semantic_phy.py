# -*- coding: utf-8 -*-
"""
Analisador Semântico para a linguagem Physio Lang (Versão Backend).

Este módulo implementa verificações semânticas sobre a AST gerada pelo parser,
incluindo verificação de tipos, escopo, declarações e inicializações.

Adaptado do arquivo src/semantic.py para uso no backend da IDE.
"""

from collections import OrderedDict

from app.services.parser_phy import (
    Programa, Declaracao, Atribuicao, Se, Para, Enquanto,
    ChamadaFuncao, ExpressaoBinaria, ExpressaoUnaria,
    AcessoLista, Literal, Identificador
)


class SemanticException(Exception):
    """Exceção lançada quando ocorre um erro semântico."""
    def __init__(self, mensagem, linha=None):
        self.mensagem = mensagem
        self.linha = linha
        super().__init__(mensagem)

    def __str__(self):
        if self.linha:
            return f"Erro semântico na linha {self.linha}: {self.mensagem}"
        return f"Erro semântico: {self.mensagem}"


class Simbolo:
    """Representa um símbolo na tabela de símbolos."""
    def __init__(self, nome, tipo_token, categoria, tipo_dado, inicializado, linha_declaracao, escopo, usado=False, qtd_parametros=None):
        self.nome = nome
        self.tipo_token = tipo_token
        self.categoria = categoria
        self.tipo_dado = tipo_dado
        self.inicializado = inicializado
        self.linha_declaracao = linha_declaracao
        self.escopo = escopo
        self.usado = usado
        self.qtd_parametros = qtd_parametros


class TabelaSimbolos:
    """Gerencia os símbolos declarados e seus escopos."""
    def __init__(self):
        self.simbolos = OrderedDict()
        self.escopos = [set()]
        self.contador_escopo = 0

    def entrar_escopo(self):
        self.escopos.append(set())
        self.contador_escopo += 1

    def sair_escopo(self):
        if len(self.escopos) > 1:
            self.escopos.pop()

    def escopo_atual(self):
        return f"escopo_{len(self.escopos) - 1}"

    def declarar(self, nome, tipo_token, categoria, tipo_dado, inicializado, linha, qtd_parametros=None):
        if categoria == "var" and nome in self.escopos[-1]:
            simbolo_existente = self.simbolos[nome]
            if simbolo_existente.categoria == "var":
                raise SemanticException(
                    f"Variável '{nome}' já foi declarada na linha {simbolo_existente.linha_declaracao}",
                    linha
                )
        if categoria == "var":
            self.escopos[-1].add(nome)
        chave = f"{nome}_linha{linha}" if categoria == "literal" else nome
        simbolo = Simbolo(nome, tipo_token, categoria, tipo_dado, inicializado, linha, self.escopo_atual(), usado=False, qtd_parametros=qtd_parametros)
        self.simbolos[chave] = simbolo

    def existe(self, nome):
        return nome in self.simbolos

    def obter(self, nome):
        return self.simbolos.get(nome)

    def marcar_usado(self, nome):
        if nome in self.simbolos:
            self.simbolos[nome].usado = True

    def marcar_inicializado(self, nome):
        if nome in self.simbolos:
            self.simbolos[nome].inicializado = True

    def adicionar_funcao(self, nome, tipo_retorno, qtd_parametros, linha):
        if nome not in self.simbolos:
            simbolo = Simbolo(nome, "FUNC", "func", tipo_retorno, True, linha, self.escopo_atual(), usado=True, qtd_parametros=qtd_parametros)
            self.simbolos[nome] = simbolo
        else:
            self.simbolos[nome].usado = True

    def adicionar_literal(self, valor, tipo_dado, linha):
        chave = str(valor)
        if chave in self.simbolos:
            self.simbolos[chave].usado = True
        else:
            tipo_token = "NUM" if tipo_dado == "numero" else "TEXTO" if tipo_dado == "texto" else "LOGICO"
            simbolo = Simbolo(str(valor), tipo_token, "literal", tipo_dado, True, linha, self.escopo_atual(), usado=True, qtd_parametros=None)
            self.simbolos[chave] = simbolo


class AnalisadorSemantico:
    """Analisador semântico que percorre a AST e verifica regras semânticas."""

    def __init__(self, ast):
        self.ast = ast
        self.tabela = TabelaSimbolos()
        self.erros = []

    def analisar(self):
        try:
            self.visitar(self.ast)
            return self.tabela
        except SemanticException as e:
            raise e

    def visitar(self, no):
        nome_metodo = f"visitar_{type(no).__name__}"
        metodo = getattr(self, nome_metodo, self.visitar_generico)
        return metodo(no)

    def visitar_generico(self, no):
        raise Exception(f"Nenhum método visitar_{type(no).__name__} definido")

    def visitar_Programa(self, no):
        for instrucao in no.instrucoes:
            self.visitar(instrucao)

    def visitar_Declaracao(self, no):
        """
        Visita declaração de variável.
        CORREÇÃO: texto x = 0 deve dar erro (numero não é compatível com texto)
        """
        tipo_expr = None
        inicializado = False

        if no.expressao:
            tipo_expr = self.visitar(no.expressao)
            inicializado = True

        if no.tipo:
            if self.tabela.existe(no.identificador):
                simbolo = self.tabela.obter(no.identificador)
                if simbolo.tipo_dado:
                    raise SemanticException(
                        f"variável '{no.identificador}' já declarada na linha {simbolo.linha_declaracao}",
                        getattr(no, 'linha', None)
                    )

            # CORREÇÃO: Verificação estrita de tipos
            if tipo_expr and no.tipo != tipo_expr:
                if no.tipo == 'texto' and tipo_expr == 'numero':
                    raise SemanticException(
                        f"tipo incompatível: variável '{no.identificador}' é do tipo 'texto', mas recebeu valor do tipo 'numero'",
                        getattr(no, 'linha', None)
                    )
                elif no.tipo == 'numero' and tipo_expr == 'texto':
                    raise SemanticException(
                        f"tipo incompatível: variável '{no.identificador}' é do tipo 'numero', mas recebeu valor do tipo 'texto'",
                        getattr(no, 'linha', None)
                    )
                elif no.tipo == 'logico' and tipo_expr != 'logico':
                    raise SemanticException(
                        f"tipo incompatível: variável '{no.identificador}' é do tipo 'logico', mas recebeu valor do tipo '{tipo_expr}'",
                        getattr(no, 'linha', None)
                    )
                elif no.tipo == 'lista' and tipo_expr != 'lista':
                    raise SemanticException(
                        f"tipo incompatível: variável '{no.identificador}' é do tipo 'lista', mas recebeu valor do tipo '{tipo_expr}'",
                        getattr(no, 'linha', None)
                    )

            tipo_final = no.tipo
        else:
            if not no.expressao:
                raise SemanticException(
                    f"declaração sem tipo explícito requer inicialização",
                    getattr(no, 'linha', None)
                )
            tipo_final = tipo_expr

        if self.tabela.existe(no.identificador) and not no.tipo:
            self.tabela.marcar_inicializado(no.identificador)
            if tipo_expr:
                simbolo = self.tabela.obter(no.identificador)
                simbolo.tipo_dado = tipo_expr
        else:
            self.tabela.declarar(no.identificador, "ID", "var", tipo_final, inicializado, getattr(no, 'linha', 0))

    def visitar_Atribuicao(self, no):
        tipo_expr = self.visitar(no.expressao)

        if not self.tabela.existe(no.identificador):
            self.tabela.declarar(no.identificador, "ID", "var", tipo_expr, True, getattr(no, 'linha', 0))
            return

        simbolo = self.tabela.obter(no.identificador)

        if simbolo.tipo_dado and tipo_expr and simbolo.tipo_dado != tipo_expr:
            raise SemanticException(
                f"tipo incompatível na atribuição: '{no.identificador}' é '{simbolo.tipo_dado}', mas expressão retorna '{tipo_expr}'",
                getattr(no, 'linha', None)
            )

        self.tabela.marcar_inicializado(no.identificador)
        if not simbolo.tipo_dado and tipo_expr:
            simbolo.tipo_dado = tipo_expr

    def visitar_Se(self, no):
        tipo_cond = self.visitar(no.condicao)
        if tipo_cond and tipo_cond != 'logico':
            raise SemanticException(
                f"condição do 'se' deve ser lógica, mas é '{tipo_cond}'",
                getattr(no, 'linha', None)
            )

        self.tabela.entrar_escopo()
        for instrucao in no.bloco_se:
            self.visitar(instrucao)
        self.tabela.sair_escopo()

        if no.bloco_senao:
            self.tabela.entrar_escopo()
            for instrucao in no.bloco_senao:
                self.visitar(instrucao)
            self.tabela.sair_escopo()

    def visitar_Para(self, no):
        tipo_inicio = self.visitar(no.inicio)
        tipo_fim = self.visitar(no.fim)

        if tipo_inicio and tipo_inicio != 'numero':
            raise SemanticException(
                f"valor inicial do 'para' deve ser número, mas é '{tipo_inicio}'",
                getattr(no, 'linha', None)
            )

        if tipo_fim and tipo_fim != 'numero':
            raise SemanticException(
                f"valor final do 'para' deve ser número, mas é '{tipo_fim}'",
                getattr(no, 'linha', None)
            )

        self.tabela.entrar_escopo()
        self.tabela.declarar(no.variavel, "ID", "var", 'numero', True, getattr(no, 'linha', 0))

        for instrucao in no.bloco:
            self.visitar(instrucao)

        self.tabela.sair_escopo()

    def visitar_Enquanto(self, no):
        tipo_cond = self.visitar(no.condicao)
        if tipo_cond and tipo_cond != 'logico':
            raise SemanticException(
                f"condição do 'enquanto' deve ser lógica, mas é '{tipo_cond}'",
                getattr(no, 'linha', None)
            )

        self.tabela.entrar_escopo()
        for instrucao in no.bloco:
            self.visitar(instrucao)
        self.tabela.sair_escopo()

    def visitar_ChamadaFuncao(self, no):
        for arg in no.argumentos:
            self.visitar(arg)

        funcoes_retorno = {
            'ler': ('numero', 0),
            'tamanho': ('numero', 1),
            'ler_sensor': ('numero', 1)
        }

        procedimentos = {
            'mostrar': 1,
            'adicionar': 2,
            'remover': 2,
            'esperar': 1,
            'iniciar_rotina': 2,
            'registrar_dado': 2,
            'gerar_relatorio': 1
        }

        if no.nome in funcoes_retorno:
            tipo_retorno, qtd_params = funcoes_retorno[no.nome]
            self.tabela.adicionar_funcao(no.nome, tipo_retorno, qtd_params, getattr(no, 'linha', 0))
            return tipo_retorno
        elif no.nome in procedimentos:
            qtd_params = procedimentos[no.nome]
            self.tabela.adicionar_funcao(no.nome, None, qtd_params, getattr(no, 'linha', 0))
            return None
        else:
            return None

    def visitar_ExpressaoBinaria(self, no):
        tipo_esq = self.visitar(no.esquerda)
        tipo_dir = self.visitar(no.direita)

        if no.operador == '+':
            if tipo_esq == 'texto' or tipo_dir == 'texto':
                return 'texto'
            if tipo_esq and tipo_esq != 'numero':
                raise SemanticException(
                    f"operador '+' requer tipos numéricos ou texto, operando esquerdo é '{tipo_esq}'",
                    getattr(no, 'linha', None)
                )
            if tipo_dir and tipo_dir != 'numero':
                raise SemanticException(
                    f"operador '+' requer tipos numéricos ou texto, operando direito é '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            return 'numero'

        elif no.operador in ['-', '*', '/', '%']:
            if no.operador == '/' and isinstance(no.direita, Literal):
                if no.direita.valor == 0:
                    raise SemanticException("divisão por zero detectada", getattr(no, 'linha', None))

            if tipo_esq and tipo_esq != 'numero':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos numéricos, operando esquerdo é '{tipo_esq}'",
                    getattr(no, 'linha', None)
                )
            if tipo_dir and tipo_dir != 'numero':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos numéricos, operando direito é '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            return 'numero'

        elif no.operador in ['>', '<', '>=', '<=']:
            if tipo_esq and tipo_esq != 'numero':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos numéricos, operando esquerdo é '{tipo_esq}'",
                    getattr(no, 'linha', None)
                )
            if tipo_dir and tipo_dir != 'numero':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos numéricos, operando direito é '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            return 'logico'

        elif no.operador == '==':
            if tipo_esq and tipo_dir and tipo_esq != tipo_dir:
                raise SemanticException(
                    f"operador '==' requer operandos do mesmo tipo, encontrado '{tipo_esq}' e '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            return 'logico'

        elif no.operador in ['e', 'ou']:
            if tipo_esq and tipo_esq != 'logico':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos lógicos, operando esquerdo é '{tipo_esq}'",
                    getattr(no, 'linha', None)
                )
            if tipo_dir and tipo_dir != 'logico':
                raise SemanticException(
                    f"operador '{no.operador}' requer operandos lógicos, operando direito é '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            return 'logico'

        return None

    def visitar_ExpressaoUnaria(self, no):
        tipo_operando = self.visitar(no.operando)
        if no.operador == 'nao':
            if tipo_operando and tipo_operando != 'logico':
                raise SemanticException(
                    f"operador 'nao' requer operando lógico, encontrado '{tipo_operando}'",
                    getattr(no, 'linha', None)
                )
            return 'logico'
        return None

    def visitar_AcessoLista(self, no):
        if not self.tabela.existe(no.identificador):
            raise SemanticException(
                f"variável '{no.identificador}' não foi declarada",
                getattr(no, 'linha', None)
            )
        self.tabela.marcar_usado(no.identificador)
        simbolo = self.tabela.obter(no.identificador)
        if not simbolo.inicializado:
            raise SemanticException(
                f"variável '{no.identificador}' pode não estar inicializada",
                getattr(no, 'linha', None)
            )
        tipo_indice = self.visitar(no.indice)
        if tipo_indice and tipo_indice != 'numero':
            raise SemanticException(
                f"índice de lista deve ser número, mas é '{tipo_indice}'",
                getattr(no, 'linha', None)
            )
        return None

    def visitar_Literal(self, no):
        self.tabela.adicionar_literal(no.valor, no.tipo, getattr(no, 'linha', 0))
        return no.tipo

    def visitar_Identificador(self, no):
        if not self.tabela.existe(no.nome):
            raise SemanticException(
                f"variável '{no.nome}' não foi declarada",
                getattr(no, 'linha', None)
            )
        self.tabela.marcar_usado(no.nome)
        simbolo = self.tabela.obter(no.nome)
        if not simbolo.inicializado:
            raise SemanticException(
                f"variável '{no.nome}' pode não estar inicializada",
                getattr(no, 'linha', None)
            )
        return simbolo.tipo_dado


def analisar_semantica(ast):
    """Função helper para análise semântica."""
    try:
        analisador = AnalisadorSemantico(ast)
        tabela = analisador.analisar()
        return {
            "success": True,
            "tabela": tabela,
            "simbolos_count": len(tabela.simbolos)
        }
    except SemanticException as e:
        return {
            "success": False,
            "error": str(e),
            "linha": e.linha
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Erro interno na análise semântica: {str(e)}",
            "linha": None
        }
