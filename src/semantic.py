# -*- coding: utf-8 -*-
"""
Analisador Semântico para a linguagem Physio Lang.

Este módulo implementa verificações semânticas sobre a AST gerada pelo parser,
incluindo verificação de tipos, escopo, declarações e inicializações.
"""

import sys
import os
from datetime import datetime
from collections import OrderedDict


class SemanticException(Exception):
    """Exceção lançada quando ocorre um erro semântico."""
    def __init__(self, mensagem, linha=None):
        self.mensagem = mensagem
        self.linha = linha
        super().__init__(mensagem)
    
    def __str__(self):
        if self.linha:
            return f"[Linha {self.linha}] Erro semântico: {self.mensagem.lower()}"
        return f"Erro semântico: {self.mensagem.lower()}"


class Simbolo:
    """
    Representa um símbolo na tabela de símbolos.
    
    Attributes:
        nome: Nome/valor do identificador
        tipo_token: Tipo do token (ID, NUM, FUNC, etc)
        categoria: Categoria do símbolo (var, func, literal)
        tipo_dado: Tipo do dado (numero, texto, logico, lista, ou None)
        inicializado: Se a variável foi inicializada (apenas para var)
        usado: Se foi usado no código
        qtd_parametros: Quantidade de parâmetros (apenas para func)
        linha_declaracao: Linha onde foi declarada
        escopo: Escopo onde foi declarada
    """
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
    
    def __repr__(self):
        return f"Simbolo({self.nome}, token={self.tipo_token}, cat={self.categoria}, tipo={self.tipo_dado}, usado={self.usado})"


class TabelaSimbolos:
    """
    Gerencia os símbolos declarados e seus escopos.
    
    A tabela mantém um dicionário ordenado de símbolos e controla escopos
    através de uma pilha de conjuntos de nomes.
    """
    def __init__(self):
        # Dicionário ordenado: nome -> Simbolo
        self.simbolos = OrderedDict()
        # Pilha de escopos: cada escopo é um conjunto de nomes de variáveis
        self.escopos = [set()]  # Escopo global
        self.contador_escopo = 0
    
    def entrar_escopo(self):
        """Cria um novo escopo (ao entrar em bloco, função, etc)."""
        self.escopos.append(set())
        self.contador_escopo += 1
    
    def sair_escopo(self):
        """Remove o escopo atual (ao sair de bloco)."""
        if len(self.escopos) > 1:
            self.escopos.pop()
    
    def escopo_atual(self):
        """Retorna o identificador do escopo atual."""
        return f"escopo_{len(self.escopos) - 1}"
    
    def declarar(self, nome, tipo_token, categoria, tipo_dado, inicializado, linha, qtd_parametros=None):
        """
        Declara um novo símbolo no escopo atual.
        
        Args:
            nome: Nome/valor do símbolo
            tipo_token: Tipo do token (ID, NUM, etc)
            categoria: Categoria (var, func, literal)
            tipo_dado: Tipo do dado (numero, texto, etc)
            inicializado: Se foi inicializado
            linha: Linha da declaração
            qtd_parametros: Quantidade de parâmetros (para funções)
        
        Raises:
            SemanticException: Se variável já foi declarada no escopo atual
        """
        # Verifica redeclaração apenas para variáveis no escopo atual
        if categoria == "var" and nome in self.escopos[-1]:
            simbolo_existente = self.simbolos[nome]
            if simbolo_existente.categoria == "var":
                raise SemanticException(
                    f"Variável '{nome}' já foi declarada na linha {simbolo_existente.linha_declaracao}",
                    linha
                )
        
        # Adiciona ao escopo atual (se for variável)
        if categoria == "var":
            self.escopos[-1].add(nome)
        
        # Cria chave única para literais (inclui linha para diferenciar)
        chave = f"{nome}_linha{linha}" if categoria == "literal" else nome
        
        # Adiciona à tabela de símbolos
        simbolo = Simbolo(nome, tipo_token, categoria, tipo_dado, inicializado, linha, self.escopo_atual(), usado=False, qtd_parametros=qtd_parametros)
        self.simbolos[chave] = simbolo
    
    def existe(self, nome):
        """
        Verifica se uma variável foi declarada em um escopo acessível
        (escopo atual ou escopo externo - não em escopos internos já encerrados).
        """
        if nome not in self.simbolos:
            return False
        
        # Se o símbolo existe, verifica se está acessível
        simbolo = self.simbolos[nome]
        
        # Extrai o número do escopo do símbolo
        escopo_simbolo = int(simbolo.escopo.split('_')[1])
        escopo_atual = len(self.escopos) - 1
        
        # O símbolo é acessível se foi declarado no escopo atual ou em um escopo externo
        # (número menor = escopo mais externo)
        return escopo_simbolo <= escopo_atual
    
    def obter(self, nome):
        """Retorna o símbolo associado ao nome."""
        return self.simbolos.get(nome)
    
    def marcar_usado(self, nome):
        """Marca uma variável como usada."""
        if nome in self.simbolos:
            self.simbolos[nome].usado = True
    
    def marcar_inicializado(self, nome):
        """Marca uma variável como inicializada."""
        if nome in self.simbolos:
            self.simbolos[nome].inicializado = True
    
    def adicionar_funcao(self, nome, tipo_retorno, qtd_parametros, linha):
        """Adiciona uma função à tabela de símbolos."""
        if nome not in self.simbolos:
            simbolo = Simbolo(nome, "FUNC", "func", tipo_retorno, True, linha, self.escopo_atual(), usado=True, qtd_parametros=qtd_parametros)
            self.simbolos[nome] = simbolo
        else:
            # Se já existe, apenas marca como usada
            self.simbolos[nome].usado = True
    
    def adicionar_literal(self, valor, tipo_dado, linha):
        """Adiciona um literal à tabela de símbolos (sem duplicação)."""
        # Usa apenas o valor como chave (sem linha) para evitar duplicatas
        chave = str(valor)
        
        # Se o literal já existe, apenas marca como usado
        if chave in self.simbolos:
            self.simbolos[chave].usado = True
        else:
            tipo_token = "NUM" if tipo_dado == "numero" else "TEXTO" if tipo_dado == "texto" else "LOGICO"
            simbolo = Simbolo(str(valor), tipo_token, "literal", tipo_dado, True, linha, self.escopo_atual(), usado=True, qtd_parametros=None)
            self.simbolos[chave] = simbolo
    
    def gerar_relatorio(self):
        """
        Gera relatório textual da tabela de símbolos (formato do slide).
        
        Returns:
            String formatada com todos os símbolos
        """
        linhas = []
        linhas.append("="*100)
        linhas.append("TABELA DE SÍMBOLOS")
        linhas.append("="*100)
        linhas.append("")
        linhas.append(f"{'Valor':<20} | {'Tipo do Token':<15} | {'Categoria':<10} | {'Tipo':<10} | {'Usada':<6} | {'Qtd Parâmetros':<15}")
        linhas.append("-"*100)
        
        if not self.simbolos:
            linhas.append("Nenhum símbolo declarado.")
        else:
            for simbolo in self.simbolos.values():
                valor = simbolo.nome
                tipo_token = simbolo.tipo_token
                categoria = simbolo.categoria
                tipo_dado = simbolo.tipo_dado if simbolo.tipo_dado else "-"
                usado = "Sim" if simbolo.usado else "Não"
                qtd_params = str(simbolo.qtd_parametros) if simbolo.qtd_parametros is not None else "-"
                
                linhas.append(f"{valor:<20} | {tipo_token:<15} | {categoria:<10} | {tipo_dado:<10} | {usado:<6} | {qtd_params:<15}")
        
        linhas.append("="*100)
        return "\n".join(linhas)


class AnalisadorSemantico:
    """
    Analisador semântico que percorre a AST e verifica regras semânticas.
    """
    
    def __init__(self, ast):
        self.ast = ast
        self.tabela = TabelaSimbolos()
        self.erros = []
        
        # Conjuntos utilitários usados para comparar tipos em cada categoria de operação
        self.tipos_aritmeticos = {'numero'}
        self.tipos_relacionais = {'numero'}
        self.tipos_logicos = {'logico'}
        self.tipos_string = {'texto'}
    
    def analisar(self):
        """
        Executa a análise semântica completa.
        
        Returns:
            TabelaSimbolos: Tabela de símbolos gerada
        
        Raises:
            SemanticException: Se houver erros semânticos
        """
        try:
            self.visitar(self.ast)
            
            # Se chegou aqui, não houve erros críticos
            return self.tabela
        
        except SemanticException as e:
            raise e
    
    def visitar(self, no):
        """Despacha a visitação para o método apropriado baseado no tipo do nó."""
        nome_metodo = f"visitar_{type(no).__name__}"
        metodo = getattr(self, nome_metodo, self.visitar_generico)  # Resolve dinamicamente o visitante
        return metodo(no)
    
    def visitar_generico(self, no):
        """Método genérico para nós não implementados."""
        raise Exception(f"Nenhum método visitar_{type(no).__name__} definido")
    
    def visitar_Programa(self, no):
        """Visita o nó raiz Programa."""
        for instrucao in no.instrucoes:
            self.visitar(instrucao)
    
    def visitar_Declaracao(self, no):
        """
        Visita declaração de variável.
        Suporta: numero x = 10 (com inicialização)
                numero x (sem inicialização)
        """
        # Verifica se há expressão de inicialização
        tipo_expr = None
        inicializado = False
        
        if no.expressao:
            tipo_expr = self.visitar(no.expressao)
            inicializado = True
        
        # TIPAGEM DINÂMICA: Se não tem tipo explícito, aceita qualquer tipo
        if no.tipo:
            # Verifica redeclaração (apenas para tipos explícitos)
            if self.tabela.existe(no.identificador):
                simbolo = self.tabela.obter(no.identificador)
                if simbolo.tipo_dado:
                    raise SemanticException(
                        f"variável '{no.identificador}' já declarada na linha {simbolo.linha_declaracao}",
                        getattr(no, 'linha', None)
                    )
            
            # Verifica compatibilidade de tipos (se tipo explícito e expressão fornecidos)
            if tipo_expr and no.tipo != tipo_expr:
                # Exceção especial: texto pode receber numero através de concatenação implícita
                # MAS isso só é válido em operações de concatenação, não em atribuição direta
                # Portanto, removemos essa exceção para atribuições diretas
                raise SemanticException(
                    f"tipo incompatível: esperado '{no.tipo}', mas expressão retorna '{tipo_expr}'",
                    getattr(no, 'linha', None)
                )
            
            tipo_final = no.tipo
        else:
            # Tipagem dinâmica requer inicialização
            if not no.expressao:
                raise SemanticException(
                    f"declaração sem tipo explícito requer inicialização",
                    getattr(no, 'linha', None)
                )
            tipo_final = tipo_expr
        
        # Declara ou atualiza a variável
        if self.tabela.existe(no.identificador) and not no.tipo:
            self.tabela.marcar_inicializado(no.identificador)
            if tipo_expr:
                simbolo = self.tabela.obter(no.identificador)
                simbolo.tipo_dado = tipo_expr
        else:
            self.tabela.declarar(no.identificador, "ID", "var", tipo_final, inicializado, getattr(no, 'linha', 0))

    
    def visitar_Atribuicao(self, no):
        """
        Visita atribuição de variável.
        Em tipagem dinâmica: x = 10 cria variável se não existir
        Em tipagem explícita: verifica compatibilidade
        """
        # Analisa expressão
        tipo_expr = self.visitar(no.expressao)
        
        # Se variável não existe, cria dinamicamente (tipagem dinâmica)
        if not self.tabela.existe(no.identificador):
            self.tabela.declarar(no.identificador, "ID", "var", tipo_expr, True, getattr(no, 'linha', 0))
            return
        
        # Variável existe - verifica compatibilidade
        simbolo = self.tabela.obter(no.identificador)
        
        if simbolo.tipo_dado and tipo_expr and simbolo.tipo_dado != tipo_expr:
            # Exceção: texto pode receber coerção de numero
            if not (simbolo.tipo_dado == 'texto' and tipo_expr == 'numero'):
                raise SemanticException(
                    f"tipo incompatível na atribuição: '{no.identificador}' é '{simbolo.tipo_dado}', mas expressão retorna '{tipo_expr}'",
                    getattr(no, 'linha', None)
                )
        
        # Marca como inicializada e atualiza tipo se dinâmico
        self.tabela.marcar_inicializado(no.identificador)
        if not simbolo.tipo_dado and tipo_expr:
            simbolo.tipo_dado = tipo_expr
    
    def visitar_Se(self, no):
        """Visita estrutura condicional SE."""
        # Verifica condição
        tipo_cond = self.visitar(no.condicao)
        if tipo_cond and tipo_cond != 'logico':
            raise SemanticException(
                f"condição do 'se' deve ser lógica, mas é '{tipo_cond}'",
                getattr(no, 'linha', None)
            )
        
        # Entra em novo escopo para o bloco SE
        self.tabela.entrar_escopo()
        for instrucao in no.bloco_se:
            self.visitar(instrucao)
        self.tabela.sair_escopo()
        
        # Se houver bloco SENAO
        if no.bloco_senao:
            self.tabela.entrar_escopo()
            for instrucao in no.bloco_senao:
                self.visitar(instrucao)
            self.tabela.sair_escopo()
    
    def visitar_Para(self, no):
        """Visita laço PARA."""
        # Analisa expressões de início e fim
        tipo_inicio = self.visitar(no.inicio)
        tipo_fim = self.visitar(no.fim)
        
        # Verifica se são números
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
        
        # Entra em novo escopo
        self.tabela.entrar_escopo()
        
        # Declara variável de controle do loop
        self.tabela.declarar(no.variavel, "ID", "var", 'numero', True, getattr(no, 'linha', 0))
        
        # Visita bloco
        for instrucao in no.bloco:
            self.visitar(instrucao)
        
        self.tabela.sair_escopo()
    
    def visitar_Enquanto(self, no):
        """Visita laço ENQUANTO."""
        # Verifica condição
        tipo_cond = self.visitar(no.condicao)
        if tipo_cond and tipo_cond != 'logico':
            raise SemanticException(
                f"condição do 'enquanto' deve ser lógica, mas é '{tipo_cond}'",
                getattr(no, 'linha', None)
            )
        
        # Entra em novo escopo
        self.tabela.entrar_escopo()
        for instrucao in no.bloco:
            self.visitar(instrucao)
        self.tabela.sair_escopo()
    
    def visitar_ChamadaFuncao(self, no):
        """
        Visita chamada de função.
        Retorna o tipo de retorno da função.
        """
        # Visita argumentos
        for arg in no.argumentos:
            self.visitar(arg)
        
        # Funções nativas que retornam valores
        funcoes_retorno = {
            'ler': ('numero', 0),
            'tamanho': ('numero', 1),
            'ler_sensor': ('numero', 1)
        }
        
        # Procedimentos (não retornam valores)
        procedimentos = {
            'mostrar': 1,
            'adicionar': 2,
            'remover': 2,
            'esperar': 1,
            'iniciar_rotina': 2,
            'registrar_dado': 2,
            'gerar_relatorio': 1
        }
        
        # Registra função/procedimento na tabela
        if no.nome in funcoes_retorno:
            tipo_retorno, qtd_params = funcoes_retorno[no.nome]
            self.tabela.adicionar_funcao(no.nome, tipo_retorno, qtd_params, getattr(no, 'linha', 0))
            return tipo_retorno
        elif no.nome in procedimentos:
            qtd_params = procedimentos[no.nome]
            self.tabela.adicionar_funcao(no.nome, None, qtd_params, getattr(no, 'linha', 0))
            return None
        else:
            # Função customizada (não implementado nesta versão)
            return None
    
    def visitar_ExpressaoBinaria(self, no):
        """Visita expressão binária com verificação de tipos."""
        tipo_esq = self.visitar(no.esquerda)
        tipo_dir = self.visitar(no.direita)
        
        # Operador de adição - aritmético ou concatenação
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
        
        # Outros operadores aritméticos
        elif no.operador in ['-', '*', '/', '%']:
            # Verifica divisão por zero literal
            if no.operador == '/' and isinstance(no.direita, Literal):
                if no.direita.valor == 0:
                    raise SemanticException(
                        "divisão por zero detectada",
                        getattr(no, 'linha', None)
                    )
            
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
        
        # Operadores relacionais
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
        
        # Operador de igualdade
        elif no.operador == '==':
            if tipo_esq and tipo_dir and tipo_esq != tipo_dir:
                raise SemanticException(
                    f"operador '==' requer operandos do mesmo tipo, encontrado '{tipo_esq}' e '{tipo_dir}'",
                    getattr(no, 'linha', None)
                )
            
            return 'logico'
        
        # Operadores lógicos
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
        """Visita expressão unária (negação lógica)."""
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
        """Visita acesso a elemento de lista."""
        # Verifica se variável existe
        if not self.tabela.existe(no.identificador):
            raise SemanticException(
                f"variável '{no.identificador}' não foi declarada",
                getattr(no, 'linha', None)
            )
        
        # Marca como usada
        self.tabela.marcar_usado(no.identificador)
        
        # Verifica se foi inicializada
        simbolo = self.tabela.obter(no.identificador)
        if not simbolo.inicializado:
            raise SemanticException(
                f"variável '{no.identificador}' pode não estar inicializada",
                getattr(no, 'linha', None)
            )
        
        # Verifica índice
        tipo_indice = self.visitar(no.indice)
        if tipo_indice and tipo_indice != 'numero':
            raise SemanticException(
                f"índice de lista deve ser número, mas é '{tipo_indice}'",
                getattr(no, 'linha', None)
            )
        
        return None
    
    def visitar_Literal(self, no):
        """Visita literal e retorna seu tipo."""
        # Adiciona literal à tabela de símbolos
        self.tabela.adicionar_literal(no.valor, no.tipo, getattr(no, 'linha', 0))
        return no.tipo
    
    def visitar_Identificador(self, no):
        """Visita identificador de variável."""
        # Verifica se existe
        if not self.tabela.existe(no.nome):
            raise SemanticException(
                f"variável '{no.nome}' não foi declarada",
                getattr(no, 'linha', None)
            )
        
        # Marca como usada
        self.tabela.marcar_usado(no.nome)
        
        # Verifica se foi inicializada
        simbolo = self.tabela.obter(no.nome)
        if not simbolo.inicializado:
            raise SemanticException(
                f"variável '{no.nome}' pode não estar inicializada",
                getattr(no, 'linha', None)
            )
        
        return simbolo.tipo_dado


# ============= IMPORTA MÓDULOS ANTERIORES =============

try:
    from lexer import obter_tokens, ler_codigo, LexicalException
    from parser import Parser, ParserException, Programa, Declaracao, Atribuicao
    from parser import Se, Para, Enquanto, ChamadaFuncao, ExpressaoBinaria
    from parser import ExpressaoUnaria, AcessoLista, Literal, Identificador
except ImportError as e:
    print(f"ERRO: Não foi possível importar módulos necessários: {e}")
    print("Certifique-se de que lexer.py e parser.py estão no mesmo diretório.")
    sys.exit(1)


# ============= LÓGICA DE LOGGING =============

def setup_logging():
    """Configura diretórios e caminhos de log."""
    log_dir = "testes/logs_execucao"
    os.makedirs(log_dir, exist_ok=True)
    
    return {
        "tabela_simbolos": os.path.join(log_dir, "tabela_simbolos.txt"),
        "erros_semanticos": os.path.join(log_dir, "erros_semanticos.txt"),
        "execucoes_semantico": os.path.join(log_dir, "execucoes_semantico.txt")
    }


def log_execucao_semantico(log_files, nome_arquivo, status, detalhes=""):
    """Registra execução do analisador semântico."""
    timestamp = datetime.now().isoformat()
    log_line = f"[{timestamp}] Arquivo: {nome_arquivo} | Status: {status} | Detalhes: {detalhes}\n"
    
    with open(log_files["execucoes_semantico"], "a", encoding="utf-8") as f:
        f.write(log_line)


def log_tabela_simbolos(log_files, nome_arquivo, tabela):
    """Salva tabela de símbolos em arquivo."""
    timestamp = datetime.now().isoformat()
    
    with open(log_files["tabela_simbolos"], "a", encoding="utf-8") as f:
        f.write(f"\n{'='*100}\n")
        f.write(f"TABELA DE SÍMBOLOS - {nome_arquivo}\n")
        f.write(f"Data/Hora: {timestamp}\n")
        f.write(tabela.gerar_relatorio())
        f.write(f"\n{'='*100}\n\n")


def log_erro_semantico(log_files, nome_arquivo, erro, linha=None):
    """Registra erros semânticos com detalhes."""
    timestamp = datetime.now().isoformat()
    
    with open(log_files["erros_semanticos"], "a", encoding="utf-8") as f:
        f.write(f"{'='*80}\n")
        f.write(f"ERRO SEMÂNTICO DETECTADO\n")
        f.write(f"Arquivo: {nome_arquivo}\n")
        f.write(f"Data/Hora: {timestamp}\n")
        
        if linha:
            f.write(f"Linha: {linha}\n")
        
        f.write(f"{'='*80}\n\n")
        f.write(f"Descrição do erro:\n{erro}\n\n")
        f.write(f"{'='*80}\n\n\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("="*80)
        print("ANALISADOR SEMÂNTICO - PHYSIO LANG")
        print("="*80)
        print("\nErro: Forneça o nome do arquivo .phy como argumento.")
        print("\nUso:")
        print("  python semantico.py <arquivo.phy>")
        print("\nExemplo:")
        print("  python semantico.py ex1_correto.phy")
        print("="*80)
        sys.exit(1)

    nome_arquivo = sys.argv[1]
    log_files = setup_logging()

    print("="*80)
    print("ANALISADOR SEMÂNTICO - PHYSIO LANG")
    print("="*80)
    print(f"\nAnalisando arquivo: {nome_arquivo}")
    print("-"*80)

    try:
        # ========== FASE 1: ANÁLISE LÉXICA ==========
        print("\n[1/3] Executando análise léxica...")
        codigo = ler_codigo(nome_arquivo)
        tokens = obter_tokens(codigo)
        print(f"✓ Análise léxica concluída: {len(tokens)} tokens encontrados.")
        
        # ========== FASE 2: ANÁLISE SINTÁTICA ==========
        print("\n[2/3] Executando análise sintática...")
        parser = Parser(tokens)
        ast = parser.parse()
        print(f"✓ Análise sintática concluída: {len(ast.instrucoes)} instruções.")
        
        # ========== FASE 3: ANÁLISE SEMÂNTICA ==========
        print("\n[3/3] Executando análise semântica...")
        analisador = AnalisadorSemantico(ast)
        tabela = analisador.analisar()
        
        # Salva tabela de símbolos
        log_tabela_simbolos(log_files, nome_arquivo, tabela)
        log_execucao_semantico(log_files, nome_arquivo, "SUCESSO", 
                              f"{len(tabela.simbolos)} símbolos na tabela.")
        
        print(f"✓ Análise semântica concluída com sucesso!")
        
        # ========== RESULTADOS ==========
        print("\n" + "="*80)
        print("ANÁLISE CONCLUÍDA COM SUCESSO")
        print("="*80)
        print(f"\n📊 Estatísticas:")
        print(f"   - Tokens processados: {len(tokens)}")
        print(f"   - Instruções na AST: {len(ast.instrucoes)}")
        print(f"   - Símbolos na tabela: {len(tabela.simbolos)}")
        
        print(f"\n📁 Arquivos gerados:")
        print(f"   - Tabela de Símbolos: {log_files['tabela_simbolos']}")
        print(f"   - Log de execução: {log_files['execucoes_semantico']}")
        
        # Imprime tabela de símbolos na tela
        print("\n")
        print(tabela.gerar_relatorio())

    except LexicalException as e:
        print(f"\n✗ ERRO LÉXICO DETECTADO")
        print(f"   {e}")
        
        log_erro_semantico(log_files, nome_arquivo, f"Erro léxico: {str(e)}")
        log_execucao_semantico(log_files, nome_arquivo, "ERRO LÉXICO", str(e))
        
        print(f"\n📁 Erro registrado em: {log_files['erros_semanticos']}")
        print("="*80)
        sys.exit(1)
    
    except ParserException as e:
        print(f"\n✗ ERRO SINTÁTICO DETECTADO")
        print(f"   Linha: {e.linha}")
        print(f"   Descrição: {e.mensagem}")
        
        log_erro_semantico(log_files, nome_arquivo, f"Erro sintático: {e.mensagem}", e.linha)
        log_execucao_semantico(log_files, nome_arquivo, "ERRO SINTÁTICO", 
                              f"Linha {e.linha}: {e.mensagem}")
        
        print(f"\n📁 Erro registrado em: {log_files['erros_semanticos']}")
        print("="*80)
        sys.exit(1)
    
    except SemanticException as e:
        print(f"\n✗ ERRO SEMÂNTICO DETECTADO")
        print(f"   Linha: {e.linha if e.linha else 'desconhecida'}")
        print(f"   Descrição: {e.mensagem}")
        
        log_erro_semantico(log_files, nome_arquivo, e.mensagem, e.linha)
        log_execucao_semantico(log_files, nome_arquivo, "ERRO SEMÂNTICO", 
                              f"Linha {e.linha}: {e.mensagem}")
        
        print(f"\n📁 Erro registrado em: {log_files['erros_semanticos']}")
        print("="*80)
        sys.exit(1)
    
    except FileNotFoundError:
        erro_msg = f"Arquivo de entrada '{nome_arquivo}' não encontrado."
        print(f"\n✗ ERRO DE SISTEMA")
        print(f"   {erro_msg}")
        
        log_erro_semantico(log_files, nome_arquivo, erro_msg)
        log_execucao_semantico(log_files, nome_arquivo, "ERRO DE SISTEMA", erro_msg)
        
        print(f"\n📁 Erro registrado em: {log_files['erros_semanticos']}")
        print("="*80)
        sys.exit(1)

    except Exception as e:
        erro_msg = f"Erro inesperado: {str(e)}"
        print(f"\n✗ ERRO INESPERADO")
        print(f"   {erro_msg}")
        
        log_erro_semantico(log_files, nome_arquivo, erro_msg)
        log_execucao_semantico(log_files, nome_arquivo, "ERRO INESPERADO", erro_msg)
        
        print(f"\n📁 Erro registrado em: {log_files['erros_semanticos']}")
        print("\n🔍 Traceback completo:")
        print("-"*80)
        import traceback
        traceback.print_exc()
        print("="*80)
        sys.exit(1)
