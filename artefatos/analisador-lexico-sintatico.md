# Analisador Sintático (Parser)

## Sumário

1. [Introdução](#1-introdução)
2. [Implementação](#2-implementação)
   - 2.1. [Estrutura do Parser](#21-estrutura-do-parser)
   - 2.2. [Árvore Sintática Abstrata (AST)](#22-árvore-sintática-abstrata-ast)
   - 2.3. [Detecção de Erros Sintáticos](#23-detecção-de-erros-sintáticos)
3. [Testes e Validação](#3-testes-e-validação)
   - 3.1. [Programas Corretos](#31-programas-corretos)
   - 3.2. [Programas com Erros Sintáticos](#32-programas-com-erros-sintáticos)
4. [Logs de Execução](#4-logs-de-execução)
5. [Como Executar](#5-como-executar)

---

## 1. Introdução

O **Analisador Sintático**, ou _Parser_, é o segundo componente do compilador da linguagem **Physio Lang (.phy)**. Sua principal responsabilidade é receber a sequência de tokens gerada pelo **Analisador Léxico (Lexer)** e verificar se esses tokens seguem a **gramática formal** da linguagem.

O parser realiza duas funções essenciais:

1. **Validação Sintática**: Verifica se a estrutura do código está correta (por exemplo, se blocos são fechados, se comandos estão completos).
2. **Geração da AST**: Constrói uma **Árvore Sintática Abstrata** (Abstract Syntax Tree), que representa hierarquicamente a estrutura lógica do programa.

Se algum erro sintático for detectado (como falta de delimitador, operador ausente, etc.), o parser **interrompe a análise** e reporta a linha e o tipo do erro.

---

## 2. Implementação

O analisador sintático foi implementado em **Python**, no arquivo `src/parser.py`. Ele utiliza a técnica de **análise descendente recursiva**, onde cada regra da gramática corresponde a um método do parser.

### 2.1. Estrutura do Parser

O parser é composto por:

- **Classe `Parser`**: Responsável pela análise sintática principal
  - `parse()`: Inicia a análise e retorna a AST completa
  - `instrucao()`: Analisa instruções individuais
  - `expressao()`, `ou()`, `e()`, `relacional()`, etc.: Implementam a precedência de operadores
  
- **Classes de Nós da AST**: Representam diferentes construtos da linguagem
  - `Programa`, `Declaracao`, `Atribuicao`
  - `Se`, `Para`, `Enquanto`
  - `ExpressaoBinaria`, `ExpressaoUnaria`
  - `ChamadaFuncao`, `Literal`, `Identificador`
  - `AcessoLista`

### 2.2. Árvore Sintática Abstrata (AST)

A AST é uma representação hierárquica do programa que abstrai detalhes sintáticos irrelevantes (como parênteses e delimitadores) e mantém apenas a estrutura lógica.

**Exemplo de AST gerada para:**
```phy
numero x = 10
mostrar(x)
```

**Representação textual:**
```
Programa:
  Declaracao: numero x
    Literal: 10 (numero)
  ChamadaFuncao: mostrar
    Identificador: x
```

A função `imprimir_ast()` gera essa representação textual indentada, facilitando a visualização da estrutura do programa.

### 2.3. Detecção de Erros Sintáticos

O parser implementa tratamento de erros através da classe `ParserException`, que:

- Captura o **tipo de erro** (token esperado vs token encontrado)
- Registra a **linha** onde o erro ocorreu
- Gera **mensagens descritivas** para auxiliar na correção
- Salva logs detalhados em `erros_parser.txt`

**Tipos de erros detectados:**
- Delimitadores não fechados (`{`, `(`, `[`)
- Operadores ausentes (`=`, `e`, `ou`)
- Palavras-chave faltantes (`de`, `ate`, `senao`)
- Estruturas incompletas (blocos sem fechamento)
- Expressões malformadas

---

## 3. Testes e Validação

Para validar o funcionamento do parser, foram criados **6 programas de teste**: 3 corretos e 3 com erros sintáticos propositais.

### 3.1. Programas Corretos

#### Programa 1: Encontrar o Menor entre Três Valores (`prog1_correto.phy`)

**Código:**
```phy
// Programa 1: Encontrar o menor entre três valores

numero a = ler()
numero b = ler()
numero c = ler()

se a < b e a < c {
    menor = a
}
senao {
    se b < c {
        menor = b
    }
    senao {
        menor = c
    }
}
```

**Descrição:** Lê três números e determina o menor usando estruturas condicionais aninhadas.

**Resultado da Análise:**
```
✓ Análise sintática concluída com sucesso!
✓ AST gerada com 6 instruções
```

**AST Gerada (simplificada):**
```
Programa:
  Declaracao: numero a
    ChamadaFuncao: ler
  Declaracao: numero b
    ChamadaFuncao: ler
  Declaracao: numero c
    ChamadaFuncao: ler
  Se:
    Condição:
      ExpressaoBinaria: e
        ExpressaoBinaria: <
          Identificador: a
          Identificador: b
        ExpressaoBinaria: <
          Identificador: a
          Identificador: c
    Bloco Se:
      Declaracao: dinâmico menor
        Identificador: a
    Bloco Senao:
      Se:
        Condição:
          ExpressaoBinaria: <
            Identificador: b
            Identificador: c
        Bloco Se:
          Declaracao: dinâmico menor
            Identificador: b
        Bloco Senao:
          Declaracao: dinâmico menor
            Identificador: c
```

---

#### Programa 2: Soma de Progressão Aritmética (`prog2_correto.phy`)

**Código:**
```phy
// Programa 2: Soma de Progressão Aritmética

numero a1 = ler()
numero r = ler()
numero n = ler()

numero soma = 0
numero termo_atual = a1

para i de 1 ate n {
    soma = soma + termo_atual
    termo_atual = termo_atual + r
}

mostrar("A soma da PA é:")
mostrar(soma)
```

**Descrição:** Calcula a soma dos n primeiros termos de uma progressão aritmética usando laço `para`.

**Resultado da Análise:**
```
✓ Análise sintática concluída com sucesso!
✓ AST gerada com 8 instruções
```

**AST Gerada (simplificada):**
```
Programa:
  Declaracao: numero a1
    ChamadaFuncao: ler
  Declaracao: numero r
    ChamadaFuncao: ler
  Declaracao: numero n
    ChamadaFuncao: ler
  Declaracao: numero soma
    Literal: 0 (numero)
  Declaracao: numero termo_atual
    Identificador: a1
  Para: i
    De:
      Literal: 1 (numero)
    Até:
      Identificador: n
    Bloco:
      Declaracao: dinâmico soma
        ExpressaoBinaria: +
          Identificador: soma
          Identificador: termo_atual
      Declaracao: dinâmico termo_atual
        ExpressaoBinaria: +
          Identificador: termo_atual
          Identificador: r
  ChamadaFuncao: mostrar
    Literal: A soma da PA é: (texto)
  ChamadaFuncao: mostrar
    Identificador: soma
```

---

#### Programa 3: Verificar se Número Contém Dígito (`prog3_correto.phy`)

**Código:**
```phy
// Programa 3: Verificar se número contém um dígito

numero x = ler()
numero y = ler()

se y < 0 ou y > 9 {
    mostrar("O dígito y deve estar entre 0 e 9")
}
senao {
    logico encontrado = falso
    
    enquanto x > 0 {
        numero digito_atual = x - ((x / 10) * 10)
        se digito_atual == y {
            encontrado = verdadeiro
        }
        x = x / 10
    }
    
    se encontrado == verdadeiro {
        mostrar("O número CONTÉM o dígito")
    }
    senao {
        mostrar("O número NÃO CONTÉM o dígito")
    }
}
```

**Descrição:** Verifica se um número x contém o dígito y (0-9) usando flag booleano e laço `enquanto`.

**Resultado da Análise:**
```
✓ Análise sintática concluída com sucesso!
✓ AST gerada com 3 instruções
```

---

### 3.2. Programas com Erros Sintáticos

#### Programa 1 (com erros): `prog1_erro.phy`

**Código com erros marcados:**
```phy
// Programa 1: Encontrar o menor entre três valores

numero a = ler()
numero b = ler()
numero c = ler()

// ERRO: Falta operador 'e' entre as condições
se a < b  a < c {
    menor = a
 // ERRO: Falta o }

senao 
    // ERRO: Falta abrir bloco com {
    se b < c {
        menor = b
    }
    senao {
        menor = c
    }
}
```

**Erros detectados:**
1. **Linha 8**: Operador lógico `e` ausente entre condições
2. **Linha 10**: Delimitador `}` não encontrado para fechar bloco
3. **Linha 12**: Falta `{` após `senao`

**Saída do Parser:**
```
✗ ERRO SINTÁTICO DETECTADO
   Linha: 8
   Descrição: Esperado DELIMITADOR_ABRE_BLOCO, encontrado IDENTIFICADOR
```

**Log de erro salvo em `erros_parser.txt`:**
```
================================================================================
ERRO SINTÁTICO DETECTADO
Arquivo: prog1_erro.phy
Data/Hora: 2025-01-15T14:30:22.123456
Linha: 8
================================================================================

Descrição do erro:
Esperado DELIMITADOR_ABRE_BLOCO, encontrado IDENTIFICADOR

================================================================================
```

---

#### Programa 2 (com erros): `prog2_erro.phy`

**Código com erros marcados:**
```phy
// Programa 2: Soma de Progressão Aritmética

numero a1 = ler()
numero r = ler()
numero n = ler()

// Erro: Falta o operador de atribuição
numero soma  0
numero termo_atual = a1

para i de 1 n {
    // Erro: Falta o 'ate' do laço para
    soma = soma + termo_atual
    termo_atual = termo_atual + r
// Erro: Falta o } para fechar o bloco do para

mostrar("A soma da PA é:")
mostrar(soma)
```

**Erros detectados:**
1. **Linha 8**: Operador de atribuição `=` ausente
2. **Linha 11**: Palavra-chave `ate` faltante no laço `para`
3. **Linha 14**: Delimitador `}` não encontrado

**Saída do Parser:**
```
✗ ERRO SINTÁTICO DETECTADO
   Linha: 8
   Descrição: Esperado OPERADOR_ATRIBUICAO, encontrado NUMERO
```

---

#### Programa 3 (com erros): `prog3_erro.phy`

**Código com erros marcados:**
```phy
// Programa 3: Verificar se número contém um dígito

numero x = ler()
// Erro: Parênteses não fechados
numero y = ler()

se y < 0 ou y > 9 {
    mostrar("O dígito y deve estar entre 0 e 9")
}
senao {
    // Erro: Tipo 'booleano' não existe, deveria ser 'logico'
    booleano encontrado = falso
    
    // Erro: Falta a condição após 'enquanto'
    enquanto  {
        // Erro: Parênteses não fechados
        numero digito_atual = x - ((x / 10) * 10
        se digito_atual == y {
            encontrado = verdadeiro
        }
        x = x / 10
    }
    
    se encontrado == verdadeiro {
        mostrar("O número CONTÉM o dígito")
    }
    senao {
        mostrar("O número NÃO CONTÉM o dígito")
    }
}
```

**Erros detectados:**
1. **Linha 12**: Tipo de dado `booleano` não reconhecido (deveria ser `logico`)
2. **Linha 15**: Falta expressão após `enquanto`
3. **Linha 17**: Parênteses não fechado corretamente

**Saída do Parser:**
```
✗ ERRO SINTÁTICO DETECTADO
   Linha: 12
   Descrição: Instrução inválida começando com 'IDENTIFICADOR'
```

---

## 4. Logs de Execução

O parser gera **4 tipos de arquivos de log** em `testes/logs_execucao/`:

### 4.1. `tokens_parser.txt`
Contém todos os tokens processados pelo lexer antes da análise sintática.

**Exemplo:**
```
--- Tokens do arquivo: prog1_correto.phy (2025-01-15T14:25:10.123456) ---
  1. (TIPO_NUMERO numero 3)
  2. (IDENTIFICADOR a 3)
  3. (OPERADOR_ATRIBUICAO = 3)
  4. (FUNCAO_LER ler 3)
  5. (DELIMITADOR_ABRE_PARENTESES ( 3)
  6. (DELIMITADOR_FECHA_PARENTESES ) 3)
...
================================================================================
```

### 4.2. `arvore_sintatica.txt`
Contém a representação textual hierárquica da AST gerada.

**Exemplo:**
```
--- AST do arquivo: prog1_correto.phy (2025-01-15T14:25:11.234567) ---
Programa:
  Declaracao: numero a
    ChamadaFuncao: ler
  Declaracao: numero b
    ChamadaFuncao: ler
...
================================================================================
```

### 4.3. `erros_parser.txt`
Registra detalhadamente todos os erros sintáticos encontrados.

**Exemplo:**
```
================================================================================
ERRO SINTÁTICO DETECTADO
Arquivo: prog2_erro.phy
Data/Hora: 2025-01-15T14:30:45.678901
Linha: 8
================================================================================

Descrição do erro:
Esperado OPERADOR_ATRIBUICAO, encontrado NUMERO

================================================================================
```

### 4.4. `execucoes_parser.txt`
Histórico resumido de todas as execuções do parser.

**Exemplo:**
```
[2025-01-15T14:25:11.234567] Arquivo: prog1_correto.phy | Status: SUCESSO | Detalhes: AST gerada com 6 instruções.
[2025-01-15T14:27:33.456789] Arquivo: prog2_correto.phy | Status: SUCESSO | Detalhes: AST gerada com 8 instruções.
[2025-01-15T14:30:22.123456] Arquivo: prog1_erro.phy | Status: ERRO SINTÁTICO | Detalhes: Linha 8: Esperado DELIMITADOR_ABRE_BLOCO, encontrado IDENTIFICADOR
[2025-01-15T14:30:45.678901] Arquivo: prog2_erro.phy | Status: ERRO SINTÁTICO | Detalhes: Linha 8: Esperado OPERADOR_ATRIBUICAO, encontrado NUMERO
```

---

## 5. Como Executar

### 5.1. Executar o Parser em um Arquivo Individual

Com o Python 3 instalado e o repositório clonado, execute:

```bash
python src/parser.py <caminho_do_arquivo.phy>
```

**Saída no console:**
```
================================================================================
ANALISADOR SINTÁTICO - PHYSIO LANG
================================================================================

Analisando arquivo: testes/pseudocodigos/prog1_correto.phy
--------------------------------------------------------------------------------

[1/2] Executando análise léxica...
✓ Análise léxica concluída: 32 tokens encontrados.

[2/2] Executando análise sintática...
✓ Análise sintática concluída com sucesso!

================================================================================
ANÁLISE CONCLUÍDA COM SUCESSO
================================================================================

📊 Estatísticas:
   - Tokens processados: 32
   - Instruções na AST: 6

📁 Arquivos gerados:
   - Tokens: testes/logs_execucao/tokens_parser.txt
   - AST (Árvore Sintática): testes/logs_execucao/arvore_sintatica.txt
   - Log de execução: testes/logs_execucao/execucoes_parser.txt

================================================================================
ÁRVORE SINTÁTICA ABSTRATA (AST)
================================================================================

Programa:
  Declaracao: numero a
    ChamadaFuncao: ler
  ...
```

### 5.2. Testar Programas com Erros

```bash
python src/parser.py testes/pseudocodigos/prog1_erro.phy
```

**Saída no console:**
```
================================================================================
ANALISADOR SINTÁTICO - PHYSIO LANG
================================================================================

Analisando arquivo: testes/pseudocodigos/prog1_erro.phy
--------------------------------------------------------------------------------

[1/2] Executando análise léxica...
✓ Análise léxica concluída: 28 tokens encontrados.

[2/2] Executando análise sintática...

✗ ERRO SINTÁTICO DETECTADO
   Linha: 8
   Descrição: Esperado DELIMITADOR_ABRE_BLOCO, encontrado IDENTIFICADOR

📁 Erro registrado em: testes/logs_execucao/erros_parser.txt
================================================================================
```