# -*- coding: utf-8 -*-
"""
Gerador de Código (Transpiler) - Physio Lang para JavaScript.
Versão Completa - Integração Total com Tabela de Símbolos

Pipeline: Lexer -> Parser -> Semântico -> Codegen
"""
import sys
import os

# Tenta importar do mesmo diretório
try:
    from parser import (
        Programa, ChamadaFuncao, Literal, Parser,
        Declaracao, Atribuicao, Se, Para, Enquanto,
        ExpressaoBinaria, ExpressaoUnaria, AcessoLista, Identificador
    )
    from lexer import obter_tokens, ler_codigo
    from semantic import AnalisadorSemantico, SemanticException
except ImportError as e:
    print(f"ERRO: Não foi possível importar módulos necessários: {e}")
    print("Verifique se lexer.py, parser.py e semantic.py estão na mesma pasta.")
    sys.exit(1)


class GeradorCodigo:
    def __init__(self, tabela_simbolos=None):
        self.saida = []                      # Buffer de linhas geradas
        self.indentacao = 0                  # Nível atual de indentação
        self.temp_count = 0                  # Contador para variáveis temporárias
        self.tabela_simbolos = tabela_simbolos
        self.variaveis_declaradas_js = set()  # Variáveis já declaradas no JS gerado
        self.escopo_atual = []               # Pilha de escopos para controle

    def gerar_temp(self):
        """Gera um nome de variável temporária único"""
        nome = f"_t{self.temp_count}"
        self.temp_count += 1
        # Temporárias são sempre declaradas
        self.variaveis_declaradas_js.add(nome)
        return nome

    def emitir(self, codigo):
        """Escreve uma linha no buffer com a indentação correta"""
        prefixo = "  " * self.indentacao
        self.saida.append(f"{prefixo}{codigo}")

    def entrar_escopo(self):
        """Entra em um novo escopo"""
        self.escopo_atual.append(set())

    def sair_escopo(self):
        """Sai do escopo atual"""
        if self.escopo_atual:
            self.escopo_atual.pop()

    def variavel_no_escopo_atual(self, nome):
        """Verifica se variável foi declarada no escopo atual"""
        if self.escopo_atual:
            return nome in self.escopo_atual[-1]
        return False

    def marcar_variavel_no_escopo(self, nome):
        """Marca variável como declarada no escopo atual"""
        if self.escopo_atual:
            self.escopo_atual[-1].add(nome)

    def precisa_declarar(self, nome):
        """
        Verifica se a variável precisa ser declarada com 'let'.
        Consulta a tabela de símbolos E o controle local.
        """
        # Se já foi declarada no JS gerado, não precisa declarar novamente
        if nome in self.variaveis_declaradas_js:
            return False
        
        # Se tem tabela de símbolos, consulta ela
        if self.tabela_simbolos:
            simbolo = self.tabela_simbolos.obter(nome)
            # Se existe na tabela e ainda não foi declarada no JS, precisa declarar
            if simbolo and simbolo.categoria == 'var':
                return True
        
        # Se não existe na tabela, é primeira vez - precisa declarar
        return True

    def marcar_declarada(self, nome):
        """Marca variável como declarada no JS"""
        self.variaveis_declaradas_js.add(nome)

    def gerar_javascript(self, ast):
        """Ponto de entrada: Recebe a AST e gera o código JS completo"""
        self.saida = []
        self.temp_count = 0
        self.variaveis_declaradas_js = set()
        self.escopo_atual = []

        # --- RUNTIME / BIBLIOTECA PADRÃO ---
        self.emitir("// ==========================================")
        self.emitir("// CÓDIGO GERADO PELO COMPILADOR PHYSIO")
        self.emitir("// ==========================================")
        self.emitir("")
        self.emitir("// --- Runtime / Funções Nativas ---")
        
        # 1. Output
        self.emitir("function mostrar(msg) { console.log(msg); }")

        # 2. Input - Implementação REAL para Node.js
        # Usa readline-sync quando disponível e sinaliza quando não estiver instalado
        self.emitir("")
        self.emitir("// Função de leitura (requer readline-sync: npm install readline-sync)")
        self.emitir("let readlineSync;")
        self.emitir("try {")
        self.emitir("    readlineSync = require('readline-sync');")
        self.emitir("} catch (e) {")
        self.emitir("    console.error('AVISO: readline-sync não encontrado. Instale com: npm install readline-sync');")
        self.emitir("    readlineSync = null;")
        self.emitir("}")
        self.emitir("")
        self.emitir("function ler(msg) {")
        self.emitir("    if (readlineSync) {")
        self.emitir("        const input = readlineSync.question(msg || '> ');")
        self.emitir("        // Tenta converter para número")
        self.emitir("        const num = parseFloat(input);")
        self.emitir("        return isNaN(num) ? input : num;")
        self.emitir("    } else {")
        self.emitir("        console.log('[INPUT SOLICITADO]: ' + (msg || ''));")
        self.emitir("        return 0; // Fallback se readline-sync não estiver disponível")
        self.emitir("    }")
        self.emitir("}")
        
        # 3. Sensor
        # Permite integração com hardware real dentro da IDE ou gera valores simulados
        self.emitir("")
        self.emitir("function ler_sensor() {")
        self.emitir("    // Tenta ler do objeto global se existir (integração IDE)")
        self.emitir("    if (typeof window !== 'undefined' && window.RehabHardware) {")
        self.emitir("        return window.RehabHardware.readGrip();")
        self.emitir("    }")
        self.emitir("    // Fallback: Simulação")
        self.emitir("    const val = Math.floor(Math.random() * 100);")
        self.emitir("    console.log('[SENSOR] Leitura: ' + val);")
        self.emitir("    return val;")
        self.emitir("}")
        
        # 4. Funções Extras
        self.emitir("")
        self.emitir("function adicionar(lista, item) { lista.push(item); }")
        self.emitir("function remover(lista) { return lista.pop(); }")
        self.emitir("function tamanho(obj) { return obj.length; }")
        self.emitir("")
        self.emitir("function esperar(segundos) {")
        self.emitir("    const start = Date.now();")
        self.emitir("    let current = null;")
        self.emitir("    do { current = Date.now(); } while (current - start < segundos * 1000);")
        self.emitir("}")

        self.emitir("")
        self.emitir("// --- Programa do Usuário ---")
        self.emitir("function main() {")
        self.indentacao += 1
        
        # Entra no escopo global da função main
        self.entrar_escopo()
        
        self.visitar(ast)
        
        # Sai do escopo global
        self.sair_escopo()
        
        self.indentacao -= 1
        self.emitir("}")
        self.emitir("")
        self.emitir("// Executar")
        self.emitir("main();")
        
        return "\n".join(self.saida)

    def visitar(self, no):
        """Dispatcher (Visitor Pattern)"""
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

    # --- Visitantes ---

    def visitar_programa(self, no):
        """Visita o programa principal"""
        for instrucao in no.instrucoes:
            res = self.visitar(instrucao)
            # Se retornou algo e é uma expressão que deve ser executada
            if res and isinstance(instrucao, (ChamadaFuncao, AcessoLista)):
                self.emitir(f"{res};")

    def visitar_chamada_funcao(self, no):
        """Visita chamada de função"""
        args = []
        for arg in no.argumentos:
            val = self.visitar(arg)  # Gera JS de cada argumento antes da interpolação
            args.append(str(val))
        
        return f"{no.nome}({', '.join(args)})"

    def visitar_literal(self, no):
        """Visita literal e retorna sua representação em JS"""
        if no.tipo == "texto": 
            # Escapa aspas dentro do texto
            valor_escapado = str(no.valor).replace('"', '\\"')
            return f'"{valor_escapado}"'
        if no.tipo == "logico": 
            return "true" if no.valor == "verdadeiro" else "false"
        if no.tipo == "lista": 
            return "[]"
        return str(no.valor)

    def visitar_declaracao(self, no):
        """
        Gera declaração de variável.
        Consulta a tabela de símbolos para decidir se usa 'let'.
        """
        # Processa a expressão se houver
        if no.expressao:
            val = self.visitar(no.expressao)
        else:
            # Valor padrão baseado no tipo
            if no.tipo == "numero": val = "0"
            elif no.tipo == "texto": val = '""'
            elif no.tipo == "logico": val = "false"
            elif no.tipo == "lista": val = "[]"
            else: val = "null"
        
        # Decide se precisa declarar
        if self.precisa_declarar(no.identificador):
            self.emitir(f"let {no.identificador} = {val};")
            self.marcar_declarada(no.identificador)
            self.marcar_variavel_no_escopo(no.identificador)
        else:
            # Já foi declarada - apenas atribui
            self.emitir(f"{no.identificador} = {val};")

    def visitar_atribuicao(self, no):
        """
        Gera atribuição de variável.
        Consulta tabela de símbolos para verificar se precisa declarar.
        """
        val = self.visitar(no.expressao)
        
        # Verifica se precisa declarar (tipagem dinâmica)
        if self.precisa_declarar(no.identificador):
            self.emitir(f"let {no.identificador} = {val};")
            self.marcar_declarada(no.identificador)
            self.marcar_variavel_no_escopo(no.identificador)
        else:
            # Já existe - apenas atribui
            self.emitir(f"{no.identificador} = {val};")

    def visitar_se(self, no):
        """Visita estrutura condicional SE"""
        cond = self.visitar(no.condicao)
        # Gera bloco do IF e empilha um novo escopo local
        self.emitir(f"if ({cond}) {{")
        self.indentacao += 1
        self.entrar_escopo()
        
        for inst in no.bloco_se:
            res = self.visitar(inst)
            if res and isinstance(inst, ChamadaFuncao): 
                self.emitir(f"{res};")
        
        self.sair_escopo()
        self.indentacao -= 1
        self.emitir("}")
        
        if no.bloco_senao:
            self.emitir("else {")
            self.indentacao += 1
            self.entrar_escopo()
            
            for inst in no.bloco_senao:
                res = self.visitar(inst)
                if res and isinstance(inst, ChamadaFuncao): 
                    self.emitir(f"{res};")
            
            self.sair_escopo()
            self.indentacao -= 1
            self.emitir("}")

    def visitar_enquanto(self, no):
        """Visita laço ENQUANTO - corrigido"""
        cond = self.visitar(no.condicao)
        # Enquanto condição for verdadeira, executa bloco interno
        self.emitir(f"while ({cond}) {{")
        self.indentacao += 1
        self.entrar_escopo()
        
        for inst in no.bloco:
            res = self.visitar(inst)
            # Importante: chamadas de função dentro do while devem ser executadas
            if res and isinstance(inst, ChamadaFuncao): 
                self.emitir(f"{res};")
        
        self.sair_escopo()
        self.indentacao -= 1
        self.emitir("}")

    def visitar_para(self, no):
        """
        Visita laço PARA.
        A variável do loop é declarada pelo próprio 'for'.
        """
        inicio = self.visitar(no.inicio)
        fim = self.visitar(no.fim)
        
        # A variável do for é sempre declarada localmente pelo for
        self.emitir(f"for (let {no.variavel} = {inicio}; {no.variavel} < {fim}; {no.variavel}++) {{")
        self.indentacao += 1
        self.entrar_escopo()
        
        # Marca a variável como declarada neste escopo
        self.marcar_variavel_no_escopo(no.variavel)
        
        for inst in no.bloco:
            res = self.visitar(inst)
            if res and isinstance(inst, ChamadaFuncao): 
                self.emitir(f"{res};")
        
        self.sair_escopo()
        self.indentacao -= 1
        self.emitir("}")

    def visitar_expressao_binaria(self, no):
        """Visita expressão binária"""
        esq = self.visitar(no.esquerda)
        dir = self.visitar(no.direita)
        
        # Mapeamento de operadores da DSL para os equivalentes JavaScript
        op_map = {
            "e": "&&", 
            "ou": "||", 
            "==": "===", 
            "!=": "!=="
        }
        op = op_map.get(no.operador, no.operador)
        
        # Para expressões simples, não precisa de temporária
        # Apenas retorna a expressão inline
        return f"({esq} {op} {dir})"

    def visitar_expressao_unaria(self, no):
        """Visita expressão unária"""
        operando = self.visitar(no.operando)
        op = "!" if no.operador == "nao" else no.operador  # Adapta operador para sintaxe JS
        
        # Retorna expressão inline
        return f"({op}{operando})"

    def visitar_acesso_lista(self, no):
        """Visita acesso a lista"""
        idx = self.visitar(no.indice)
        return f"{no.identificador}[{idx}]"

    def visitar_identificador(self, no):
        """Visita identificador de variável"""
        return no.nome


# --- BLOCO PRINCIPAL ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("=" * 80)
        print("COMPILADOR PHYSIO LANG - GERADOR DE CÓDIGO")
        print("=" * 80)
        print("\nUso: python codegen.py <arquivo.phy>")
        print("\nExemplo:")
        print("  python codegen.py ex1_correto.phy")
        print("=" * 80)
        sys.exit(1)

    nome_arquivo = sys.argv[1]

    os.makedirs("testes/logs_execucao", exist_ok=True)
    caminho_saida = "testes/logs_execucao/codigo_gerado.js"

    print("=" * 80)
    print("COMPILADOR PHYSIO LANG - GERADOR DE CÓDIGO")
    print("=" * 80)
    print(f"\nCompilando: {nome_arquivo}")
    print("-" * 80)

    try:
        # O fluxo abaixo executa todo o pipeline (lexer -> parser -> semântico -> codegen)
        # garantindo que cada etapa valide a anterior antes de prosseguir.
        # ========== FASE 1: ANÁLISE LÉXICA ==========
        print("\n[1/4] Executando análise léxica...")
        codigo = ler_codigo(nome_arquivo)
        tokens = obter_tokens(codigo)
        print(f"✓ Análise léxica concluída: {len(tokens)} tokens encontrados.")

        # ========== FASE 2: ANÁLISE SINTÁTICA ==========
        print("\n[2/4] Executando análise sintática...")
        parser = Parser(tokens)
        ast = parser.parse()
        print(f"✓ Análise sintática concluída: {len(ast.instrucoes)} instruções.")

        # ========== FASE 3: ANÁLISE SEMÂNTICA ==========
        print("\n[3/4] Executando análise semântica...")
        analisador = AnalisadorSemantico(ast)
        tabela = analisador.analisar()
        print(f"✓ Análise semântica concluída: {len(tabela.simbolos)} símbolos na tabela.")

        # ========== FASE 4: GERAÇÃO DE CÓDIGO ==========
        print("\n[4/4] Gerando código JavaScript...")
        gerador = GeradorCodigo(tabela_simbolos=tabela)
        js_final = gerador.gerar_javascript(ast)

        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(js_final)

        print(f"✓ Código JavaScript gerado com sucesso!")

        # ========== RESULTADOS ==========
        print("\n" + "=" * 80)
        print("COMPILAÇÃO CONCLUÍDA COM SUCESSO")
        print("=" * 80)
        print(f"\n📊 Estatísticas:")
        print(f"   - Tokens processados: {len(tokens)}")
        print(f"   - Instruções na AST: {len(ast.instrucoes)}")
        print(f"   - Símbolos na tabela: {len(tabela.simbolos)}")
        print(f"   - Variáveis declaradas no JS: {len(gerador.variaveis_declaradas_js)}")
        
        print(f"\n📁 Arquivo gerado: {caminho_saida}")
        print("\n💡 Para executar:")
        print(f"   1. Instale readline-sync: npm install readline-sync")
        print(f"   2. Execute: node {caminho_saida}")
        
        print("\n" + "-" * 80)
        print("Prévia do código gerado (primeiras 30 linhas):")
        print("-" * 80)
        linhas = js_final.split("\n")
        for i, linha in enumerate(linhas[:30], 1):
            print(f"{i:3d} | {linha}")
        if len(linhas) > 30:
            print("...")
            print(f"\nTotal: {len(linhas)} linhas geradas")
        print("=" * 80)

    except SemanticException as e:
        print(f"\n✗ ERRO SEMÂNTICO DETECTADO")
        print(f"   Linha: {e.linha if e.linha else 'desconhecida'}")
        print(f"   Descrição: {e.mensagem}")
        print("=" * 80)
        sys.exit(1)

    except Exception as e:
        print(f"\n✗ Erro durante a compilação: {e}")
        import traceback
        traceback.print_exc()
        print("=" * 80)
        sys.exit(1)
