#!/usr/bin/env python3
"""
Physio Lang Compiler - Main Entry Point
Integra todos os módulos: Léxico → Sintático → Semântico → Gerador de Código
"""

import sys
import os
from pathlib import Path

# Adicionar diretório src ao path
sys.path.insert(0, str(Path(__file__).parent))

from lexer import Lexer
from parser import Parser
from semantic import AnalisadorSemantico
from codegen import GeradorCodigo


def print_banner():
    """Exibe banner do compilador"""
    print("=" * 80)
    print(" " * 20 + "COMPILADOR PHYSIO LANG")
    print(" " * 15 + "Physiotherapy Programming Language")
    print("=" * 80)
    print()


def criar_diretorio_logs():
    """Cria diretório de logs se não existir"""
    logs_dir = Path("testes/logs_execucao")
    logs_dir.mkdir(parents=True, exist_ok=True)
    return logs_dir


def salvar_log(arquivo, conteudo):
    """Salva conteúdo em arquivo de log"""
    try:
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write(conteudo)
        print(f"✓ Arquivo salvo: {arquivo}")
    except Exception as e:
        print(f"✗ Erro ao salvar {arquivo}: {e}")


def compilar(arquivo_entrada):
    """
    Executa pipeline completo de compilação
    
    Args:
        arquivo_entrada: Caminho do arquivo .phy
        
    Returns:
        bool: True se compilação foi bem-sucedida, False caso contrário
    """
    print(f"📂 Arquivo de entrada: {arquivo_entrada}\n")
    
    # Verificar se arquivo existe
    if not os.path.exists(arquivo_entrada):
        print(f"✗ ERRO: Arquivo '{arquivo_entrada}' não encontrado!")
        return False
    
    # Ler código fonte
    try:
        with open(arquivo_entrada, 'r', encoding='utf-8') as f:
            codigo_fonte = f.read()
        print(f"✓ Código fonte carregado ({len(codigo_fonte)} caracteres)\n")
    except Exception as e:
        print(f"✗ ERRO ao ler arquivo: {e}")
        return False
    
    # Criar diretório de logs
    logs_dir = criar_diretorio_logs()
    
    # ===================================================================
    # FASE 1: ANÁLISE LÉXICA
    # ===================================================================
    print("=" * 80)
    print("FASE 1: ANÁLISE LÉXICA")
    print("=" * 80)
    
    try:
        lexer = Lexer(codigo_fonte)
        tokens = lexer.tokenize()
        
        if lexer.erros:
            print(f"\n✗ ERROS LÉXICOS DETECTADOS ({len(lexer.erros)}):")
            for erro in lexer.erros:
                print(f"  [Linha {erro['linha']}] {erro['mensagem']}")
            
            # Salvar erros
            erros_texto = "\n".join([f"[Linha {e['linha']}] {e['mensagem']}" for e in lexer.erros])
            salvar_log(logs_dir / "erros.txt", erros_texto)
            return False
        
        print(f"✓ Análise léxica concluída: {len(tokens)} tokens identificados")
        
        # Salvar tokens
        tokens_texto = "\n".join([f"{t['tipo']}: {t['valor']} (linha {t['linha']})" for t in tokens])
        salvar_log(logs_dir / "tokens.txt", tokens_texto)
        print()
        
    except Exception as e:
        print(f"✗ ERRO na análise léxica: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # ===================================================================
    # FASE 2: ANÁLISE SINTÁTICA
    # ===================================================================
    print("=" * 80)
    print("FASE 2: ANÁLISE SINTÁTICA")
    print("=" * 80)
    
    try:
        parser = Parser(tokens)
        ast = parser.parse()
        
        if parser.erros:
            print(f"\n✗ ERROS SINTÁTICOS DETECTADOS ({len(parser.erros)}):")
            for erro in parser.erros:
                print(f"  {erro}")
            
            # Salvar erros
            erros_texto = "\n".join(parser.erros)
            salvar_log(logs_dir / "erros_parser.txt", erros_texto)
            return False
        
        print(f"✓ Análise sintática concluída: {len(ast)} instruções na AST")
        
        # Salvar AST
        import json
        ast_texto = json.dumps(ast, indent=2, ensure_ascii=False)
        salvar_log(logs_dir / "arvore_sintatica.txt", ast_texto)
        print()
        
    except Exception as e:
        print(f"✗ ERRO na análise sintática: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # ===================================================================
    # FASE 3: ANÁLISE SEMÂNTICA
    # ===================================================================
    print("=" * 80)
    print("FASE 3: ANÁLISE SEMÂNTICA")
    print("=" * 80)
    
    try:
        analisador = AnalisadorSemantico()
        resultado = analisador.analisar(ast)
        
        if not resultado['sucesso']:
            print(f"\n✗ ERROS SEMÂNTICOS DETECTADOS ({len(resultado['erros'])}):")
            for erro in resultado['erros']:
                print(f"  {erro}")
            
            # Salvar erros
            erros_texto = "\n".join(resultado['erros'])
            salvar_log(logs_dir / "erros_semanticos.txt", erros_texto)
            return False
        
        print(f"✓ Análise semântica concluída: {len(resultado['tabela_simbolos'])} símbolos")
        
        # Salvar tabela de símbolos
        salvar_log(logs_dir / "tabela_simbolos.txt", resultado['tabela_simbolos_formatada'])
        print()
        
    except Exception as e:
        print(f"✗ ERRO na análise semântica: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # ===================================================================
    # FASE 4: GERAÇÃO DE CÓDIGO
    # ===================================================================
    print("=" * 80)
    print("FASE 4: GERAÇÃO DE CÓDIGO JAVASCRIPT")
    print("=" * 80)
    
    try:
        gerador = GeradorCodigo()
        codigo_js = gerador.gerar(ast)
        
        print(f"✓ Código JavaScript gerado ({len(codigo_js)} caracteres)")
        
        # Salvar código gerado
        salvar_log(logs_dir / "codigo_gerado.js", codigo_js)
        print()
        
    except Exception as e:
        print(f"✗ ERRO na geração de código: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # ===================================================================
    # COMPILAÇÃO CONCLUÍDA
    # ===================================================================
    print("=" * 80)
    print("✅ COMPILAÇÃO CONCLUÍDA COM SUCESSO!")
    print("=" * 80)
    print(f"\n📊 Estatísticas:")
    print(f"   - Tokens processados: {len(tokens)}")
    print(f"   - Instruções na AST: {len(ast)}")
    print(f"   - Símbolos na tabela: {len(resultado['tabela_simbolos'])}")
    print(f"   - Tamanho do código JS: {len(codigo_js)} caracteres")
    
    print(f"\n📁 Arquivos gerados em: {logs_dir}/")
    print(f"   - tokens.txt")
    print(f"   - arvore_sintatica.txt")
    print(f"   - tabela_simbolos.txt")
    print(f"   - codigo_gerado.js")
    
    print(f"\n💡 Para executar o código gerado:")
    print(f"   node {logs_dir}/codigo_gerado.js")
    print()
    
    return True


def main():
    """Função principal"""
    print_banner()
    
    # Verificar argumentos
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo.phy>")
        print("\nExemplos:")
        print("  python src/main.py testes/testes_validos/teste1.phy")
        print("  python src/main.py testes/aplicacoes/exemplo1_luva_sensorial.phy")
        sys.exit(1)
    
    arquivo_entrada = sys.argv[1]
    
    # Executar compilação
    sucesso = compilar(arquivo_entrada)
    
    # Código de saída
    sys.exit(0 if sucesso else 1)


if __name__ == "__main__":
    main()

