# -*- coding: utf-8 -*-
"""
Serviço de Geração de Código (Transpiler) para Physio Lang.

Transforma a AST (Árvore Sintática Abstrata) em código JavaScript executável.
"""

import sys
import os

try:
    from app.services.parser_phy import (
        Programa, ChamadaFuncao, Literal, Parser,
        Declaracao, Atribuicao, Se, Para, Enquanto,
        ExpressaoBinaria, ExpressaoUnaria, AcessoLista, Identificador
    )
    from app.services.lexer_phy import obter_tokens
    from app.services.semantic_phy import AnalisadorSemantico, SemanticException
except ImportError:
    # Fallback para testes locais fora do container
    pass


class GeradorCodigo:
    def __init__(self):
        self.saida = []
        self.indentacao = 0   
        self.temp_count = 0   

    def gerar_temp(self):
        """Gera um nome de variável temporária único"""
        nome = f"_t{self.temp_count}"
        self.temp_count += 1
        return nome

    def emitir(self, codigo):
        """Função auxiliar que escreve uma linha no buffer de saída"""
        prefixo = "  " * self.indentacao
        self.saida.append(f"{prefixo}{codigo}")

    def gerar_javascript(self, ast):
        """Ponto de entrada: Recebe a AST inteira e gera o código JS"""
        self.saida = []
        self.temp_count = 0

        # --- RUNTIME (Ambiente de Execução no Browser/Client) ---
        self.emitir("// ==========================================")
        self.emitir("// CÓDIGO GERADO PELO REHABSENSE COMPILER")
        self.emitir("// ==========================================")
        self.emitir("")
        self.emitir("// --- Runtime / Biblioteca Padrão ---")
        
        # 1. Output
        self.emitir("function mostrar(msg) { console.log(msg); }")
        
        # 2. Input (Simulado, o certo seria abrir um prompt na UI)
        self.emitir("async function ler(msg) {")
        self.emitir("    console.log('[INPUT] ' + msg);")
        self.emitir("    return 'valor_simulado';")
        self.emitir("}")
        
        # 3. Sensor (Integração com Hardware)
        # Preparado para que o frontend injete o valor real
        self.emitir("function ler_sensor() {")
        self.emitir("    if (typeof window !== 'undefined' && window.RehabHardware) {")
        self.emitir("        return window.RehabHardware.readGrip();")
        self.emitir("    }")
        self.emitir("    const val = Math.floor(Math.random() * 100);")
        self.emitir("    console.log('[SENSOR SIMULADO] Leitura: ' + val);")
        self.emitir("    return val;")
        self.emitir("}")
        
        # 4. Funções Auxiliares
        self.emitir("function adicionar(lista, item) { lista.push(item); }")
        self.emitir("function remover(lista) { return lista.pop(); }")
        self.emitir("function tamanho(obj) { return obj.length; }")
        # Delay (usando promise)
        self.emitir("function esperar(segundos) {")
        self.emitir("    const start = Date.now();")
        self.emitir("    let current = null;")
        self.emitir("    do { current = Date.now(); } while (current - start < segundos * 1000);")
        self.emitir("}")

        self.emitir("")
        self.emitir("// --- Lógica do Usuário ---")
        self.emitir("async function main() {")
        self.indentacao += 1
        
        self.visitar(ast)
        
        self.indentacao -= 1
        self.emitir("}")
        self.emitir("")
        self.emitir("// Executar programa")
        self.emitir("main().catch(console.error);")
        
        return "\n".join(self.saida)

    def visitar(self, no):
        if isinstance(no, Programa): return self.visitar_programa(no)
        elif isinstance(no, ChamadaFuncao): return self.visitar_chamada_funcao(no)
        elif isinstance(no, Literal): return self.visitar_literal(no)
        elif isinstance(no, Declaracao): return self.visitar_declaracao(no)
        elif isinstance(no, Atribuicao): return self.visitar_atribuicao(no)
        elif isinstance(no, Se): return self.visitar_se(no)
        elif isinstance(no, Para): return self.visitar_para(no)
        elif isinstance(no, Enquanto): return self.visitar_enquanto(no)
        elif isinstance(no, ExpressaoBinaria): return self.visitar_expressao_binaria(no)
        elif isinstance(no, ExpressaoUnaria): return self.visitar_expressao_unaria(no)
        elif isinstance(no, AcessoLista): return self.visitar_acesso_lista(no)
        elif isinstance(no, Identificador): return self.visitar_identificador(no)
        return None

    # --- Implementações ---

    def visitar_programa(self, no):
        for instrucao in no.instrucoes:
            res = self.visitar(instrucao)
            if res and isinstance(instrucao, (ChamadaFuncao, AcessoLista)):
                self.emitir(f"{res};")

    def visitar_chamada_funcao(self, no):
        prefix = "await " if no.nome == "ler" else ""
        
        args = [str(self.visitar(arg)) for arg in no.argumentos]
        return f"{prefix}{no.nome}({', '.join(args)})"

    def visitar_literal(self, no):
        if no.tipo == "texto": return f'"{no.valor}"'
        if no.tipo == "logico": return "true" if no.valor == "verdadeiro" else "false"
        if no.tipo == "lista": return "[]"
        return str(no.valor)

    def visitar_declaracao(self, no):
        valor_padrao = "null"
        if no.tipo == "numero": valor_padrao = "0"
        elif no.tipo == "texto": valor_padrao = '""'
        elif no.tipo == "logico": valor_padrao = "false"
        elif no.tipo == "lista": valor_padrao = "[]"

        valor_final = self.visitar(no.expressao) if no.expressao else valor_padrao
        self.emitir(f"let {no.identificador} = {valor_final};")

    def visitar_atribuicao(self, no):
        valor = self.visitar(no.expressao)
        self.emitir(f"{no.identificador} = {valor};")

    def visitar_se(self, no):
        condicao = self.visitar(no.condicao)
        self.emitir(f"if ({condicao}) {{")
        self.indentacao += 1
        for inst in no.bloco_se:
            res = self.visitar(inst)
            if res and isinstance(inst, ChamadaFuncao): self.emitir(f"{res};")
        self.indentacao -= 1
        self.emitir("}")
        
        if no.bloco_senao:
            self.emitir("else {")
            self.indentacao += 1
            for inst in no.bloco_senao:
                res = self.visitar(inst)
                if res and isinstance(inst, ChamadaFuncao): self.emitir(f"{res};")
            self.indentacao -= 1
            self.emitir("}")

    def visitar_enquanto(self, no):
        condicao = self.visitar(no.condicao)
        self.emitir(f"while ({condicao}) {{")
        self.indentacao += 1
        for inst in no.bloco:
            res = self.visitar(inst)
            if res and isinstance(inst, ChamadaFuncao): self.emitir(f"{res};")
        self.indentacao -= 1
        self.emitir("}")

    def visitar_para(self, no):
        inicio = self.visitar(no.inicio)
        fim = self.visitar(no.fim)
        self.emitir(f"for (let {no.variavel} = {inicio}; {no.variavel} < {fim}; {no.variavel}++) {{")
        self.indentacao += 1
        for inst in no.bloco:
            res = self.visitar(inst)
            if res and isinstance(inst, ChamadaFuncao): self.emitir(f"{res};")
        self.indentacao -= 1
        self.emitir("}")

    def visitar_expressao_binaria(self, no):
        esq = self.visitar(no.esquerda)
        dir = self.visitar(no.direita)
        temp = self.gerar_temp()
        op_map = {"e": "&&", "ou": "||", "==": "===", "!=": "!=="}
        op = op_map.get(no.operador, no.operador)
        self.emitir(f"var {temp} = {esq} {op} {dir};")
        return temp

    def visitar_expressao_unaria(self, no):
        operando = self.visitar(no.operando)
        temp = self.gerar_temp()
        op = "!" if no.operador == "nao" else no.operador
        self.emitir(f"var {temp} = {op}{operando};")
        return temp

    def visitar_acesso_lista(self, no):
        indice = self.visitar(no.indice)
        return f"{no.identificador}[{indice}]"

    def visitar_identificador(self, no):
        return no.nome


def transpilar_codigo(codigo_fonte: str) -> dict:
    """
    Função helper para ser chamada pelo endpoint.
    Executa: Lexer -> Parser -> Semântico -> Codegen
    """
    try:
        # 1. Lexer
        tokens = obter_tokens(codigo_fonte)

        # 2. Parser
        parser = Parser(tokens)
        ast = parser.parse()

        # 3. Análise Semântica
        analisador = AnalisadorSemantico(ast)
        analisador.analisar()

        # 4. Codegen
        gerador = GeradorCodigo()
        js_code = gerador.gerar_javascript(ast)

        return {
            "success": True,
            "javascript_code": js_code,
            "ast_nodes": len(ast.instrucoes)
        }
    except SemanticException as e:
        return {
            "success": False,
            "error": str(e),
            "error_line": e.linha
        }
    except Exception as e:
        # Tenta extrair linha do erro se disponível
        error_line = None
        error_str = str(e)

        # Padrão: "linha X" ou "line X"
        import re
        match = re.search(r'[Ll]inha\s+(\d+)', error_str)
        if match:
            error_line = int(match.group(1))

        return {
            "success": False,
            "error": error_str,
            "error_line": error_line
        }