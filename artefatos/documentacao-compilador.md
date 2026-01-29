# Documentação do Compilador

## Sumário

1. [Arquitetura Geral do Compilador](#1-arquitetura-geral-do-compilador)
2. [Implementação em Python](#2-implementação-em-python)
   - 2.1. [Versão do Python](#21-versão-do-python)
   - 2.2. [Dependências](#22-dependências)
   - 2.3. [Instalação e Configuração](#23-instalação-e-configuração)
3. [Fluxo Completo de Compilação](#3-fluxo-completo-de-compilação)
4. [Estrutura de Pastas do Compilador](#4-estrutura-de-pastas-do-compilador)
5. [Analisador Léxico (Lexer)](#5-analisador-léxico-lexer)
6. [Analisador Sintático (Parser)](#6-analisador-sintático-parser)
7. [Estrutura Intermediária](#7-estrutura-intermediária)
8. [Analisador Semântico](#8-analisador-semântico)
   - 8.1. [Introdução](#81-introdução)
   - 8.2. [Implementação](#82-implementação)
     - 8.2.1. [Estrutura do Analisador Semântico](#821-estrutura-do-analisador-semântico)
     - 8.2.2. [Tabela de Símbolos](#822-tabela-de-símbolos)
     - 8.2.3. [Verificações Semânticas](#823-verificações-semânticas)
     - 8.2.4. [Detecção de Erros Semânticos](#824-detecção-de-erros-semânticos)
   - 8.3. [Logs de Execução](#83-logs-de-execução)
   - 8.4. [Como Executar](#84-como-executar)
9. [Gerador de Código](#9-gerador-de-código)
   - 9.1. [Introdução](#91-introdução)
   - 9.2. [Arquitetura do Gerador](#92-arquitetura-do-gerador)
     - 9.2.1. [Estrutura da Classe `GeradorCodigo`](#921-estrutura-da-classe-geradorcodigo)
   - 9.3. [Ambiente de Execução (Runtime)](#93-ambiente-de-execução-runtime)
     - 9.3.1. [Funções Injetadas](#931-funções-injetadas)
   - 9.4. [Estratégias de Tradução](#94-estratégias-de-tradução)
     - 9.4.1. [Variáveis e Atribuições](#941-variáveis-e-atribuições)
     - 9.4.2. [Estruturas de Controle](#942-estruturas-de-controle)
     - 9.4.3. [Expressões](#943-expressões)
   - 9.5. [Como Executar](#95-como-executar)
10. [Integração com o Vibe Coding (IA)](#10-integração-com-o-vibe-coding-ia)
    - 10.1. [Arquitetura da Integração](#101-arquitetura-da-integração)
    - 10.2. [API de Compilação](#102-api-de-compilação)
    - 10.3. [Fluxo IDE → IA → Compilador](#103-fluxo-ide--ia--compilador)
    - 10.4. [Formato de Resposta](#104-formato-de-resposta)
11. [Testes do Compilador](#11-testes-do-compilador)
    - 11.1. [Testes Positivos](#111-testes-positivos)
    - 11.2. [Testes Negativos](#112-testes-negativos)
    - 11.3. [Testes Automatizados](#113-testes-automatizados)
    - 11.4. [Logs de Execução](#114-logs-de-execução)
    - 11.5. [tokens.txt](#115-tokenstxt)
    - 11.6. [erros.txt](#116-errorstxt)
    - 11.7. [arvore_sintatica.txt](#117-arvore_sintaticatxt)
12. [Exemplos de Entrada/Saída](#12-exemplos-de-entradasaída)
13. [Como Estender a Linguagem](#13-como-estender-a-linguagem)
14. [Decisões Técnicas Fundamentais](#14-decisões-técnicas-fundamentais)
15. [Limitações Atuais](#15-limitações-atuais)
16. [Vídeo Demonstrativo](#16-vídeo-demonstrativo)

---

# 1. Arquitetura Geral do Compilador

O compilador Physio Lang é um **transpiler** que converte código fonte escrito em Physio Lang (extensão `.phy`) para código JavaScript executável. A arquitetura segue o padrão clássico de compiladores, dividida em fases sequenciais e independentes.

## 1.1. Visão Geral

O compilador é composto por **quatro componentes principais**, cada um responsável por uma fase específica do processo de compilação:

```
┌─────────────┐
│ Código .phy │
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│ 1. Analisador       │
│    Léxico (Lexer)   │ → Tokens
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│ 2. Analisador       │
│    Sintático        │ → AST
│    (Parser)         │
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│ 3. Analisador       │
│    Semântico        │ → Tabela de Símbolos
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│ 4. Gerador de       │
│    Código           │ → JavaScript
│    (Codegen)        │
└──────┬──────────────┘
       │
       ▼
┌─────────────┐
│ Código .js  │
└─────────────┘
```

## 1.2. Princípios de Design

- **Separação de Responsabilidades**: Cada fase tem uma responsabilidade única e bem definida
- **Pipeline Sequencial**: Cada fase depende apenas da saída da fase anterior
- **Tratamento de Erros**: Erros são detectados o mais cedo possível e reportados com precisão
- **Extensibilidade**: Arquitetura permite adicionar novas funcionalidades sem modificar componentes existentes

## 1.3. Tecnologias Utilizadas

- **Linguagem**: Python 3.11+
- **Padrões de Projeto**: Visitor Pattern (para análise semântica e geração de código)
- **Linguagem Alvo**: JavaScript (ES6+)
- **Integração**: FastAPI (para uso via API REST)

---

# 2. Implementação em Python

O compilador Physio Lang é implementado inteiramente em **Python**, uma linguagem escolhida por sua legibilidade, facilidade de manutenção e rico ecossistema de bibliotecas.

## 2.1. Versão do Python

**Requisito mínimo**: Python **3.11** ou superior

**Justificativa da versão**:

- **Type Hints Aprimorados**: Python 3.11 introduz melhorias significativas no sistema de tipos, essenciais para análise semântica
- **Performance**: Até 25% mais rápido que versões anteriores
- **Mensagens de Erro Melhores**: Facilita debug durante desenvolvimento
- **Pattern Matching**: Recurso útil para análise de AST (embora não usado extensivamente no momento)

**Verificar versão instalada**:

```bash
python --version
# Saída esperada: Python 3.11.x ou superior
```

## 2.2. Dependências

O compilador possui **zero dependências externas** para funcionamento standalone. Os módulos principais (`lexer.py`, `parser.py`, `semantic.py`, `codegen.py`) utilizam apenas a **biblioteca padrão do Python**.

### 2.2.1. Dependências do Compilador Standalone

**Nenhuma dependência externa necessária** para compilação básica.

Módulos da biblioteca padrão utilizados:

- `re` - Expressões regulares (tokenização)
- `dataclasses` - Classes de dados para nós da AST
- `typing` - Type hints
- `datetime` - Timestamps em logs
- `pathlib` - Manipulação de caminhos de arquivo
- `sys` - Argumentos de linha de comando

### 2.2.2. Dependências da Integração com IDE (Opcional)

Para uso via API REST (integração com IDE RehabSense), as seguintes dependências são necessárias:

```txt
fastapi==0.115.0           # Framework web para API REST
uvicorn[standard]==0.32.0  # Servidor ASGI
sqlalchemy==2.0.35         # ORM para banco de dados
psycopg2-binary==2.9.9     # Driver PostgreSQL
pydantic==2.9.2            # Validação de dados
pydantic-settings==2.6.0   # Configurações da aplicação
alembic==1.13.3            # Migrações de banco de dados
python-dotenv==1.0.1       # Variáveis de ambiente
passlib[bcrypt]==1.7.4     # Hashing de senhas
bcrypt==3.2.2              # Algoritmo de hashing
python-jose[cryptography]==3.3.0  # JWT tokens
python-multipart==0.0.12   # Upload de arquivos
httpx==0.27.0              # Cliente HTTP assíncrono
openai==1.12.0             # Integração com OpenAI (assistente IA)
langgraph==0.2.45          # Grafos de linguagem para IA
email-validator==2.2.0     # Validação de emails
```

**Localização**: `src/ide/backend/requirements.txt`

## 2.3. Instalação e Configuração

### 2.3.1. Instalação do Python

**Windows**:

1. Baixar instalador oficial: [python.org/downloads](https://www.python.org/downloads/)
2. Durante instalação, marcar "Add Python to PATH"
3. Verificar instalação: `python --version`

**Linux (Ubuntu/Debian)**:

```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

**macOS**:

```bash
brew install python@3.11
```

### 2.3.2. Configuração do Ambiente

#### Opção 1: Uso Standalone (Sem Dependências)

Para compilar programas Physio Lang sem integração com IDE:

```bash
# Clonar repositório
git clone <repo-url>
cd 2025-2B-T11-CC08-G02

# Executar compilador diretamente
python src/lexer.py testes/exemplo1_menor_tres.phy
python src/parser.py testes/exemplo1_menor_tres.phy
python src/semantic.py testes/exemplo1_menor_tres.phy
python src/codegen.py testes/exemplo1_menor_tres.phy
```

**Nenhuma instalação adicional necessária!**

#### Opção 2: Integração com IDE (Com Dependências)

Para executar a IDE RehabSense com backend FastAPI:

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Instalar dependências
pip install -r src/ide/backend/requirements.txt

# Executar backend
cd src/ide/backend
uvicorn main:app --reload
```

### 2.3.3. Estrutura de Diretórios

Após instalação, a estrutura deve estar assim:

```
2025-2B-T11-CC08-G02/
├── src/
│   ├── lexer.py          # ✅ Pronto para uso
│   ├── parser.py         # ✅ Pronto para uso
│   ├── semantic.py       # ✅ Pronto para uso
│   ├── codegen.py        # ✅ Pronto para uso
│   └── ide/
│       └── backend/
│           ├── requirements.txt  # Dependências opcionais
│           └── main.py          # API REST (opcional)
├── testes/
│   ├── exemplo1_menor_tres.phy
│   └── logs_execucao/
└── artefatos/
    └── documentacao-compilador.md  # Este arquivo
```

### 2.3.4. Verificação da Instalação

Testar se tudo está funcionando:

```bash
# Testar lexer
python src/lexer.py testes/exemplo1_menor_tres.phy
# Saída esperada: tokens.txt gerado com sucesso

# Testar parser
python src/parser.py testes/exemplo1_menor_tres.phy
# Saída esperada: arvore_sintatica.txt gerado

# Testar análise semântica
python src/semantic.py testes/exemplo1_menor_tres.phy
# Saída esperada: tabela_simbolos.txt gerado

# Testar geração de código
python src/codegen.py testes/exemplo1_menor_tres.phy
# Saída esperada: codigo_gerado.js criado
```

**Todos os comandos devem executar sem erros!**

### 2.3.5. Organização de Módulos

O código está organizado em módulos independentes:

| Módulo       | Arquivo           | Responsabilidade    | Dependências Internas |
| ------------ | ----------------- | ------------------- | --------------------- |
| **Lexer**    | `src/lexer.py`    | Tokenização         | Nenhuma               |
| **Parser**   | `src/parser.py`   | Análise sintática   | Nenhuma               |
| **Semantic** | `src/semantic.py` | Análise semântica   | `parser.py` (AST)     |
| **Codegen**  | `src/codegen.py`  | Geração de código   | `parser.py` (AST)     |
| **Main**     | `src/main.py`     | Integração completa | Todos os acima        |

**Vantagem da modularidade**: Cada módulo pode ser usado separadamente ou em conjunto.

---

# 3. Fluxo Completo de Compilação

O processo de compilação segue um fluxo linear e sequencial, onde cada fase transforma a entrada da fase anterior em uma representação mais abstrata e processável.

## 2.1. Pipeline de Compilação

```
┌─────────────────────────────────────────────────────────────────┐
│                    CÓDIGO FONTE (.phy)                          │
│  numero x = 10                                                   │
│  se x > 5 {                                                      │
│      mostrar("Maior")                                           │
│  }                                                               │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│ FASE 1: ANÁLISE LÉXICA (Lexer)                                  │
│                                                                  │
│ Entrada: Sequência de caracteres                                │
│ Processo: Tokenização                                           │
│ Saída: Lista de tokens                                          │
│                                                                  │
│ Tokens gerados:                                                 │
│  [(TIPO_NUMERO, numero, 1),                                     │
│   (IDENTIFICADOR, x, 1),                                        │
│   (OPERADOR_ATRIBUICAO, =, 1),                                  │
│   (NUMERO, 10, 1),                                              │
│   (PALAVRA_SE, se, 2),                                          │
│   ...]                                                           │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│ FASE 2: ANÁLISE SINTÁTICA (Parser)                              │
│                                                                  │
│ Entrada: Lista de tokens                                        │
│ Processo: Parsing recursivo descendente                         │
│ Saída: Árvore Sintática Abstrata (AST)                         │
│                                                                  │
│ AST gerada:                                                     │
│  Programa:                                                      │
│    Declaracao(numero x = 10)                                    │
│    Se(x > 5):                                                   │
│      Bloco:                                                     │
│        ChamadaFuncao(mostrar, "Maior")                          │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│ FASE 3: ANÁLISE SEMÂNTICA (Semantic Analyzer)                   │
│                                                                  │
│ Entrada: AST                                                    │
│ Processo: Verificação de tipos, escopos, inicialização         │
│ Saída: AST validada + Tabela de Símbolos                       │
│                                                                  │
│ Verificações realizadas:                                        │
│  ✓ Variável 'x' declarada e inicializada                        │
│  ✓ Tipo de 'x' é numero                                        │
│  ✓ Condição do 'se' é lógica                                    │
│  ✓ Função 'mostrar' existe e tem argumentos corretos           │
│                                                                  │
│ Tabela de Símbolos:                                             │
│  x (var, numero, inicializada)                                  │
│  mostrar (func, procedimento)                                    │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│ FASE 4: GERAÇÃO DE CÓDIGO (Code Generator)                      │
│                                                                  │
│ Entrada: AST validada                                           │
│ Processo: Tradução para JavaScript                              │
│ Saída: Código JavaScript                                        │
│                                                                  │
│ Código gerado:                                                  │
│  async function main() {                                        │
│    let x = 10;                                                  │
│    var _t0 = x > 5;                                             │
│    if (_t0) {                                                   │
│      mostrar("Maior");                                          │
│    }                                                             │
│  }                                                               │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CÓDIGO JAVASCRIPT (.js)                      │
└─────────────────────────────────────────────────────────────────┘
```

## 2.2. Tratamento de Erros

Cada fase pode detectar erros específicos:

- **Fase 1 (Léxica)**: Caracteres inválidos, strings não fechadas, números malformados
- **Fase 2 (Sintática)**: Tokens inesperados, estruturas malformadas, blocos não fechados
- **Fase 3 (Semântica)**: Variáveis não declaradas, tipos incompatíveis, erros de escopo
- **Fase 4 (Geração)**: Raramente falha (erros já foram detectados nas fases anteriores)

**Comportamento**: Quando um erro é detectado, o pipeline é interrompido e uma mensagem de erro detalhada é gerada.

---

# 4. Estrutura de Pastas do Compilador

A organização do código do compilador segue uma estrutura modular e clara:

```
src/
├── lexer.py              # Analisador léxico
├── parser.py             # Analisador sintático
├── semantic.py           # Analisador semântico
├── codegen.py            # Gerador de código JavaScript
│
└── ide/                  # Integração com IDE
    └── backend/
        └── app/
            └── services/
                ├── lexer_phy.py      # Wrapper do lexer para API
                ├── parser_phy.py     # Wrapper do parser para API
                ├── semantic_phy.py   # Wrapper do semântico para API
                └── codegen.py        # Wrapper do gerador para API
```

## 4.1. Arquivos Principais

### `src/lexer.py`

Implementação completa do analisador léxico. Contém:

- Classe `Token`: Representação de tokens
- Classe `LexicalException`: Exceção para erros léxicos
- Função `obter_tokens()`: Função principal de tokenização

### `src/parser.py`

Implementação completa do analisador sintático. Contém:

- Classes de nós da AST (`Programa`, `Declaracao`, `Se`, `Para`, etc.)
- Classe `Parser`: Parser recursivo descendente
- Função `parse()`: Função principal de parsing

### `src/semantic.py`

Implementação completa do analisador semântico. Contém:

- Classe `Simbolo`: Entrada na tabela de símbolos
- Classe `TabelaSimbolos`: Gerenciamento de símbolos e escopos
- Classe `AnalisadorSemantico`: Visitor para análise semântica
- Classe `SemanticException`: Exceção para erros semânticos

### `src/codegen.py`

Implementação completa do gerador de código. Contém:

- Classe `GeradorCodigo`: Visitor para geração de JavaScript
- Métodos de geração para cada tipo de nó da AST
- Injeção de runtime JavaScript

## 4.2. Arquivos de Teste

```
testes/
├── pseudocodigos/           # Exemplos de código válido
│   ├── exemplo1.phy
│   ├── exemplo2.phy
│   └── ...
├── testes_validos/          # Testes que compilam corretamente
│   ├── teste1.phy
│   └── ...
├── testes_invalidados/      # Testes com erros intencionais
│   ├── teste1.phy
│   └── ...
└── logs_execucao/          # Logs gerados durante compilação
    ├── tokens.txt
    ├── erros.txt
    ├── arvore_sintatica.txt
    ├── tabela_simbolos.txt
    ├── erros_semanticos.txt
    └── codigo_gerado.js
```

---

# 5. Analisador Léxico (Lexer)

O **Analisador Léxico** é a primeira fase do compilador, responsável por converter o código fonte (sequência de caracteres) em uma lista de **tokens** (unidades léxicas).

## 5.1. Responsabilidades

- **Tokenização**: Dividir o código fonte em unidades léxicas reconhecíveis
- **Identificação**: Reconhecer palavras reservadas, operadores, delimitadores
- **Validação**: Detectar caracteres inválidos e estruturas malformadas
- **Rastreamento**: Manter informações de linha e posição para reporte de erros

## 5.2. Implementação

O lexer está implementado em `src/lexer.py` e utiliza uma abordagem **baseada em autômatos finitos**, percorrendo o código caractere por caractere.

### 5.2.1. Classe `Token`

Cada token é representado por uma instância da classe `Token`:

```python
class Token:
    def __init__(self, tipo, valor, linha):
        self.tipo = tipo      # Tipo do token (ex: 'IDENTIFICADOR')
        self.valor = valor    # Valor literal do token
        self.linha = linha    # Linha onde foi encontrado
```

**Exemplo:**

```python
Token('IDENTIFICADOR', 'x', 1)
Token('NUMERO', 10, 1)
Token('OPERADOR_ATRIBUICAO', '=', 1)
```

### 4.2.2. Tipos de Tokens Reconhecidos

#### Palavras Reservadas

- Tipos: `numero`, `texto`, `logico`, `lista`
- Valores: `verdadeiro`, `falso`
- Controle: `se`, `senao`, `para`, `enquanto`, `de`, `ate`
- Operadores lógicos: `e`, `ou`, `nao`

#### Procedimentos e Funções

- Procedimentos: `mostrar`, `adicionar`, `remover`, `esperar`, `iniciar_rotina`, `registrar_dado`, `gerar_relatorio`
- Funções: `ler`, `tamanho`, `ler_sensor`

#### Operadores

- Aritméticos: `+`, `-`, `*`, `/`, `%`
- Relacionais: `>`, `<`, `>=`, `<=`, `==`, `!=`
- Atribuição: `=`

#### Delimitadores

- Blocos: `{`, `}`
- Parênteses: `(`, `)`
- Colchetes: `[`, `]`
- Vírgula: `,`
- Comentário: `//`

#### Literais

- Números: Inteiros e decimais (`123`, `45.67`)
- Textos: Strings delimitadas por aspas (`"texto"`)
- Lógicos: `verdadeiro`, `falso`

#### Identificadores

- Nomes de variáveis: Sequências de letras, dígitos e underscore (`variavel`, `x1`, `nome_paciente`)

## 4.3. Processo de Tokenização

O lexer percorre o código fonte caractere por caractere, aplicando regras específicas:

1. **Espaços em branco**: Ignorados (exceto para contagem de linhas)
2. **Comentários**: Linhas iniciadas com `//` são completamente ignoradas
3. **Strings**: Caracteres entre aspas duplas são agrupados em um único token `TEXTO`
4. **Números**: Sequências de dígitos (com ponto decimal opcional) são agrupados em `NUMERO`
5. **Identificadores**: Sequências alfanuméricas são verificadas contra palavras reservadas
6. **Operadores**: Símbolos especiais são reconhecidos (incluindo operadores de dois caracteres como `>=`, `==`)

## 4.4. Tratamento de Erros Léxicos

O lexer detecta e reporta os seguintes tipos de erros:

- **Caractere não reconhecido**: Símbolos que não fazem parte do alfabeto da linguagem
- **String não terminada**: String iniciada com `"` mas não fechada antes do fim da linha/arquivo
- **Número malformado**: Números com múltiplos pontos decimais ou formato inválido

**Exemplo de erro:**

```
ERRO LÉXICO: Caractere não reconhecido '@' na linha 5
```

## 4.5. Saída do Lexer

O lexer retorna uma lista de tokens que será consumida pelo parser:

```python
[
    Token('TIPO_NUMERO', 'numero', 1),
    Token('IDENTIFICADOR', 'x', 1),
    Token('OPERADOR_ATRIBUICAO', '=', 1),
    Token('NUMERO', 10, 1),
    Token('PALAVRA_SE', 'se', 2),
    ...
]
```

---

# 5. Analisador Sintático (Parser)

O **Analisador Sintático** é a segunda fase do compilador, responsável por verificar se a sequência de tokens segue as regras gramaticais da linguagem e construir a **Árvore Sintática Abstrata (AST)**.

## 5.1. Responsabilidades

- **Validação Sintática**: Verificar se os tokens formam estruturas válidas
- **Construção da AST**: Criar uma representação hierárquica do programa
- **Detecção de Erros**: Identificar estruturas malformadas e tokens inesperados
- **Preservação de Contexto**: Manter informações de linha para reporte de erros

## 5.2. Implementação

O parser está implementado em `src/parser.py` e utiliza uma abordagem de **parsing recursivo descendente** (top-down), onde cada regra gramatical é implementada como uma função recursiva.

### 5.2.1. Estrutura da AST

A AST é composta por nós que representam diferentes construções da linguagem:

#### Nós Principais

**`Programa`**: Nó raiz contendo todas as instruções

```python
Programa(instrucoes=[...])
```

**`Declaracao`**: Declaração de variável com tipo opcional

```python
Declaracao(tipo='numero', identificador='x', expressao=...)
```

**`Atribuicao`**: Atribuição de valor a variável existente

```python
Atribuicao(identificador='x', expressao=...)
```

**`Se`**: Estrutura condicional if/else

```python
Se(condicao=..., bloco_se=[...], bloco_senao=[...])
```

**`Para`**: Laço de repetição for

```python
Para(variavel='i', inicio=..., fim=..., bloco=[...])
```

**`Enquanto`**: Laço while

```python
Enquanto(condicao=..., bloco=[...])
```

**`ChamadaFuncao`**: Chamada de função ou procedimento

```python
ChamadaFuncao(nome='mostrar', argumentos=[...])
```

**`ExpressaoBinaria`**: Operações binárias (+, -, \*, /, ==, etc.)

```python
ExpressaoBinaria(esquerda=..., operador='+', direita=...)
```

**`ExpressaoUnaria`**: Operações unárias (nao, -)

```python
ExpressaoUnaria(operador='nao', operando=...)
```

**`AcessoLista`**: Acesso a elemento de lista por índice

```python
AcessoLista(identificador='lista', indice=...)
```

**`Literal`**: Valores literais (números, strings, booleanos)

```python
Literal(valor=10, tipo='numero')
```

**`Identificador`**: Referência a variável

```python
Identificador(nome='x')
```

### 5.2.2. Gramática Implementada

O parser implementa a gramática formal da Physio Lang de forma recursiva:

```
<programa> → <instrucao>*

<instrucao> → <declaracao_tipada>
            | <declaracao>
            | <atribuicao>
            | <estrutura_se>
            | <estrutura_para>
            | <estrutura_enquanto>
            | <chamada_funcao>

<declaracao_tipada> → TIPO IDENTIFICADOR = <expressao>
<declaracao> → IDENTIFICADOR = <expressao>
<atribuicao> → IDENTIFICADOR = <expressao>

<estrutura_se> → se <expressao> { <bloco> } [senao { <bloco> }]
<estrutura_para> → para IDENTIFICADOR de <expressao> ate <expressao> { <bloco> }
<estrutura_enquanto> → enquanto <expressao> { <bloco> }

<expressao> → <ou>
<ou> → <e> (ou <e>)*
<e> → <relacional> (e <relacional>)*
<relacional> → <aditivo> (OPERADOR_RELACIONAL <aditivo>)*
<aditivo> → <multiplicativo> (OPERADOR_ARITMETICO <multiplicativo>)*
<multiplicativo> → <unario> (OPERADOR_ARITMETICO <unario>)*
<unario> → OPERADOR_NAO <unario> | '-' <unario> | <primario>
<primario> → NUMERO | TEXTO | VALOR_VERDADEIRO | VALOR_FALSO | IDENTIFICADOR
            | <acesso_lista> | <chamada_funcao> | '(' <expressao> ')'
```

### 5.2.3. Processo de Parsing

O parser utiliza uma abordagem **recursiva descendente**:

1. **Início**: Chama `parse()` que retorna um nó `Programa`
2. **Instruções**: Para cada token, identifica o tipo de instrução e chama a função apropriada
3. **Expressões**: Resolve expressões respeitando precedência de operadores
4. **Blocos**: Processa blocos recursivamente, criando estruturas aninhadas
5. **Validação**: Verifica se delimitadores estão balanceados e estruturas estão completas

### 5.2.4. Tratamento de Erros Sintáticos

O parser detecta e reporta os seguintes tipos de erros:

- **Token inesperado**: Token encontrado em contexto onde não é esperado
- **Token faltante**: Token obrigatório não encontrado
- **Estrutura malformada**: Blocos não fechados, expressões incompletas
- **Delimitadores desbalanceados**: Parênteses, chaves ou colchetes não fechados

**Exemplo de erro:**

```
ERRO SINTÁTICO na linha 5: Esperado DELIMITADOR_FECHA_BLOCO, encontrado EOF
```

## 5.3. Saída do Parser

O parser retorna uma instância de `Programa` contendo a AST completa:

```python
Programa(
    instrucoes=[
        Declaracao('numero', 'x', Literal(10, 'numero')),
        Se(
            ExpressaoBinaria(Identificador('x'), '>', Literal(5, 'numero')),
            bloco_se=[ChamadaFuncao('mostrar', [Literal('Maior', 'texto')])]
        )
    ]
)
```

---

# 6. Estrutura Intermediária

Durante o processo de compilação, o código fonte é transformado em diferentes representações intermediárias, cada uma mais abstrata que a anterior.

## 6.1. Tokens

**Formato**: Lista de objetos `Token`

**Estrutura**:

```
(tipo, valor, linha)
```

**Exemplo**:

```
(TIPO_NUMERO numero 1)
(IDENTIFICADOR x 1)
(OPERADOR_ATRIBUICAO = 1)
(NUMERO 10 1)
(PALAVRA_SE se 2)
(IDENTIFICADOR x 2)
(OPERADOR_RELACIONAL > 2)
(NUMERO 5 2)
```

**Armazenamento**: `testes/logs_execucao/tokens.txt`

## 6.2. Árvore Sintática Abstrata (AST)

**Formato**: Estrutura hierárquica de nós

**Estrutura**:

```
Programa:
  Declaracao: tipo identificador = expressao
  Se:
    Condição: expressao
    Bloco Se: [instrucoes]
    Bloco Senao: [instrucoes]
  Para: variavel
    De: expressao
    Até: expressao
    Bloco: [instrucoes]
```

**Exemplo**:

```
Programa:
  Declaracao: numero x
    Literal: 10 (numero)
  Se:
    Condição:
      ExpressaoBinaria: >
        Identificador: x
        Literal: 5 (numero)
    Bloco Se:
      ChamadaFuncao: mostrar
        Literal: Maior (texto)
```

**Armazenamento**: `testes/logs_execucao/arvore_sintatica.txt`

## 6.3. Gramática Formal

A gramática da Physio Lang é definida por regras de produção BNF (Backus-Naur Form):

### Regras Principais

```
<programa> → <instrucao>*

<instrucao> → <declaracao_tipada>
            | <declaracao>
            | <atribuicao>
            | <estrutura_se>
            | <estrutura_para>
            | <estrutura_enquanto>
            | <chamada_funcao>

<declaracao_tipada> → (TIPO_NUMERO | TIPO_TEXTO | TIPO_LOGICO | TIPO_LISTA)
                      IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>

<declaracao> → IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>

<atribuicao> → IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>

<estrutura_se> → PALAVRA_SE <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO
                 [PALAVRA_SENAO DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO]

<estrutura_para> → PALAVRA_PARA IDENTIFICADOR PALAVRA_DE <expressao>
                   PALAVRA_ATE <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO

<estrutura_enquanto> → PALAVRA_ENQUANTO <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO

<bloco> → <instrucao>*

<expressao> → <ou>

<ou> → <e> (OPERADOR_OU <e>)*

<e> → <relacional> (OPERADOR_E <relacional>)*

<relacional> → <aditivo> (OPERADOR_RELACIONAL <aditivo>)*

<aditivo> → <multiplicativo> (OPERADOR_ARITMETICO <multiplicativo>)*

<multiplicativo> → <unario> (OPERADOR_ARITMETICO <unario>)*

<unario> → OPERADOR_NAO <unario>
         | OPERADOR_ARITMETICO '-' <unario>
         | <primario>

<primario> → NUMERO
           | TEXTO
           | VALOR_VERDADEIRO
           | VALOR_FALSO
           | IDENTIFICADOR
           | <acesso_lista>
           | <chamada_funcao>
           | DELIMITADOR_ABRE_PARENTESES <expressao> DELIMITADOR_FECHA_PARENTESES
           | DELIMITADOR_ABRE_COLCHETE DELIMITADOR_FECHA_COLCHETE

<acesso_lista> → IDENTIFICADOR DELIMITADOR_ABRE_COLCHETE <expressao> DELIMITADOR_FECHA_COLCHETE

<chamada_funcao> → (PROCEDIMENTO_* | FUNCAO_* | IDENTIFICADOR)
                   DELIMITADOR_ABRE_PARENTESES <argumentos>? DELIMITADOR_FECHA_PARENTESES

<argumentos> → <expressao> (DELIMITADOR_VIRGULA <expressao>)*
```

### Precedência de Operadores

A precedência é implementada através da hierarquia de regras:

1. **Parênteses**: Máxima precedência
2. **Unários**: `nao`, `-` (negativo)
3. **Multiplicativos**: `*`, `/`, `%`
4. **Aditivos**: `+`, `-`
5. **Relacionais**: `>`, `<`, `>=`, `<=`, `==`, `!=`
6. **Lógicos**: `e`, `ou`

---

# 7. Analisador Semântico

## 7.1. Introdução

O **Analisador Semântico** é o terceiro componente do compilador da linguagem **Physio Lang (.phy)**. Sua principal responsabilidade é receber a **Árvore Sintática Abstrata (AST)** gerada pelo Parser e verificar a **correção semântica** do programa, garantindo que o código faça sentido logicamente.

O analisador semântico realiza três funções essenciais:

1. **Análise Contextual**: Verifica declarações, inicializações e uso de variáveis dentro do contexto apropriado.
2. **Verificação de Tipos**: Garante que operações sejam realizadas com tipos compatíveis.
3. **Geração da Tabela de Símbolos**: Cria estrutura de dados que armazena informações sobre todas as variáveis, funções e literais do programa.

Se algum erro semântico for detectado (variável não declarada, tipos incompatíveis, divisão por zero, etc.), o analisador **interrompe a execução** e reporta a linha e a natureza do erro.

---

## 7.2. Implementação

O analisador semântico foi implementado em **Python**, no arquivo `src/semantic.py`. Ele utiliza o padrão de projeto **Visitor** para percorrer recursivamente os nós da AST e aplicar as regras semânticas da linguagem.

### 7.2.1. Estrutura do Analisador Semântico

O analisador é composto por três classes principais:

#### **Classe `Simbolo`**

Representa uma entrada na tabela de símbolos.

**Atributos:**

- `nome`: Nome ou valor do símbolo
- `tipo_token`: Tipo do token (`ID`, `NUM`, `FUNC`, `TEXTO`, `LOGICO`)
- `categoria`: Categoria do símbolo (`var`, `func`, `literal`)
- `tipo_dado`: Tipo do dado (`numero`, `texto`, `logico`, `lista`, ou `None`)
- `inicializado`: Se a variável foi inicializada
- `usado`: Se o símbolo foi referenciado no código
- `qtd_parametros`: Quantidade de parâmetros (apenas para funções)
- `linha_declaracao`: Linha onde foi declarado
- `escopo`: Escopo onde o símbolo existe

---

#### **Classe `TabelaSimbolos`**

Gerencia todos os símbolos do programa e seus escopos.

**Métodos principais:**

- `entrar_escopo()`: Cria novo escopo (blocos se, para, enquanto)
- `sair_escopo()`: Remove o escopo atual
- `declarar()`: Adiciona nova variável à tabela
- `existe()`: Verifica se símbolo foi declarado
- `obter()`: Retorna símbolo pelo nome
- `marcar_usado()`: Marca símbolo como usado
- `marcar_inicializado()`: Marca variável como inicializada
- `adicionar_funcao()`: Registra função nativa
- `adicionar_literal()`: Registra literal (sem duplicação)
- `gerar_relatorio()`: Gera relatório textual da tabela

**Estrutura interna:**

- Dicionário ordenado de símbolos (`OrderedDict`)
- Pilha de escopos (conjuntos de nomes de variáveis)
- Contador de escopos para identificação única

**Funcionamento dos escopos:**

```python
# Escopo global (escopo_0)
escopos = [{'x', 'y'}]

# Entra em bloco 'se' (escopo_1)
escopos = [{'x', 'y'}, {'temp', 'i'}]

# Sai do bloco 'se'
escopos = [{'x', 'y'}]
```

---

#### **Classe `AnalisadorSemantico`**

Implementa o padrão Visitor para percorrer a AST.

**Métodos visitantes:**

- `visitar_Programa()`: Ponto de entrada, visita todas as instruções
- `visitar_Declaracao()`: Verifica declarações e tipos
- `visitar_Atribuicao()`: Valida atribuições e compatibilidade
- `visitar_Se()`: Valida condições e gerencia escopos
- `visitar_Para()`: Valida laços e declara variável de controle
- `visitar_Enquanto()`: Valida laços condicionais
- `visitar_ChamadaFuncao()`: Registra funções e valida argumentos
- `visitar_ExpressaoBinaria()`: Verifica operadores e tipos
- `visitar_ExpressaoUnaria()`: Valida operadores unários
- `visitar_Literal()`: Registra literais na tabela
- `visitar_Identificador()`: Verifica declaração e inicialização
- `visitar_AcessoLista()`: Valida acesso a elementos de lista

**Fluxo de execução:**

1. Recebe AST do parser
2. Percorre recursivamente cada nó
3. Aplica verificações semânticas específicas
4. Preenche tabela de símbolos
5. Retorna tabela ou lança exceção em caso de erro

---

#### **Classe `SemanticException`**

Exceção lançada quando ocorre erro semântico.

**Atributos:**

- `mensagem`: Descrição do erro
- `linha`: Linha onde o erro ocorreu

**Formato de saída:**

```
[Linha N] Erro semântico: descrição do erro
```

---

### 7.2.2. Tabela de Símbolos

A tabela de símbolos segue o formato especificado com as seguintes colunas:

```
====================================================================================================
TABELA DE SÍMBOLOS
====================================================================================================
Valor                | Tipo do Token   | Categoria  | Tipo       | Usada  | Qtd Parâmetros
----------------------------------------------------------------------------------------------------
ler                  | FUNC            | func       | numero     | Sim    | 0
x                    | ID              | var        | numero     | Sim    | -
0                    | NUM             | literal    | numero     | Sim    | -
====================================================================================================
```

**Colunas da tabela:**

| Coluna             | Descrição                                    |
| ------------------ | -------------------------------------------- |
| **Valor**          | Nome ou valor do símbolo                     |
| **Tipo do Token**  | `ID`, `NUM`, `FUNC`, `TEXTO`, `LOGICO`       |
| **Categoria**      | `var`, `func`, `literal`                     |
| **Tipo**           | `numero`, `texto`, `logico`, `lista`, ou `-` |
| **Usada**          | `Sim` ou `Não`                               |
| **Qtd Parâmetros** | Número de parâmetros (funções) ou `-`        |

---

**Categorias de símbolos:**

#### **1. Variáveis (`var`)**

Identificadores declarados pelo usuário.

- **Tipo do Token**: `ID`
- **Tipo**: tipo da variável ou `-` (tipagem dinâmica)
- **Qtd Parâmetros**: `-`

#### **2. Funções (`func`)**

Funções e procedimentos nativos da linguagem.

- **Tipo do Token**: `FUNC`
- **Tipo**: tipo de retorno ou `-` (procedimento)
- **Qtd Parâmetros**: número de argumentos esperados

#### **3. Literais (`literal`)**

Valores constantes no código.

- **Tipo do Token**: `NUM`, `TEXTO`, `LOGICO`
- **Tipo**: tipo do literal
- **Qtd Parâmetros**: `-`

---

**Características importantes:**

- Literais não são duplicados (mesmo valor aparece apenas uma vez)
- Funções são registradas na primeira chamada
- Variáveis locais têm escopo próprio
- Informação de uso é rastreada para detectar variáveis não utilizadas

---

### 7.2.3. Verificações Semânticas

O analisador implementa **7 tipos principais de verificações**:

#### **7.2.3.1. Declaração e Redeclaração de Variáveis**

**Regra:** Uma variável não pode ser redeclarada no mesmo escopo com tipo explícito.

**Comportamentos:**

- **Tipagem dinâmica**: Primeira atribuição declara automaticamente
- **Tipagem explícita**: Variável deve ser declarada antes de uso
- **Redeclaração**: Com tipo explícito no mesmo escopo é erro
- **Escopos aninhados**: Variáveis são locais ao seu bloco

**Cenários válidos:**

- Declarar variável com tipo explícito
- Reatribuir valor sem redeclarar
- Declarar em tipagem dinâmica (primeira atribuição)

**Cenários inválidos:**

- Redeclarar variável com tipo explícito no mesmo escopo

---

#### **7.2.3.2. Uso de Variáveis Não Inicializadas**

**Regra:** Toda variável deve ser inicializada antes de ser usada.

**Formas de inicialização:**

- Declaração com atribuição: `numero x = 10`
- Atribuição posterior: `x = 20`

**Verificação:**

- Todo uso de identificador verifica se foi inicializado
- Erro gerado se variável declarada mas não inicializada

---

#### **7.2.3.3. Verificação de Tipos**

**Regra:** Operações devem ser realizadas entre tipos compatíveis.

**Tabela de compatibilidade:**

| Operação             | Tipos aceitos       | Resultado |
| -------------------- | ------------------- | --------- |
| `+` (aritmética)     | `numero` + `numero` | `numero`  |
| `+` (concatenação)   | `texto` + qualquer  | `texto`   |
| `-`, `*`, `/`, `%`   | `numero` + `numero` | `numero`  |
| `>`, `<`, `>=`, `<=` | `numero` + `numero` | `logico`  |
| `==`                 | Mesmo tipo          | `logico`  |
| `e`, `ou`            | `logico` + `logico` | `logico`  |
| `nao`                | `logico`            | `logico`  |

**Características especiais:**

- **Coerção automática**: `texto` + `numero` → `texto`
- **Concatenação**: Operador `+` com texto sempre resulta em texto
- **Comparações**: Apenas números podem ser comparados com `>`, `<`, `>=`, `<=`
- **Igualdade**: Operador `==` aceita qualquer tipo, mas ambos devem ser iguais

---

#### **7.2.3.4. Divisão por Zero**

**Regra:** Divisão por zero literal é detectada em tempo de compilação.

**Verificação:**

- Detecta quando divisor é literal inteiro `0`
- Previne erros evidentes antes da execução

**Limitação:**

- Não detecta divisão por variável com valor zero (erro em runtime)

---

#### **7.2.3.5. Erros de Escopo**

**Regra:** Variáveis declaradas em blocos internos não são acessíveis fora deles.

**Gerenciamento de escopos:**

- Pilha de escopos mantida pela `TabelaSimbolos`
- Entrada automática em blocos (`se`, `para`, `enquanto`)
- Saída automática ao fim do bloco
- Variáveis globais acessíveis em todos os escopos

**Hierarquia:**

```
escopo_0 (global)
    ├── escopo_1 (bloco 'se')
    │   └── escopo_2 (bloco 'para' aninhado)
    └── escopo_1 (bloco 'senao')
```

---

#### **7.2.3.6. Condições em Estruturas de Controle**

**Regra:** Condições de `se` e `enquanto` devem ser do tipo `logico`.

**Verificações:**

- Tipo da expressão condicional deve ser `logico`
- Comparações relacionais retornam `logico`
- Expressões lógicas compostas (`e`, `ou`) validadas

**Estruturas afetadas:**

- `se <condicao> { ... }`
- `enquanto <condicao> { ... }`

---

#### **7.2.3.7. Limites de Laços**

**Regra:** Valores inicial e final de laços `para` devem ser numéricos.

**Verificações:**

- Expressão de início deve ser tipo `numero`
- Expressão de fim deve ser tipo `numero`
- Variável de controle declarada automaticamente como `numero`

**Comportamento especial:**

- Variável de controle tem escopo local ao laço
- Marcada como "Não Usada" se apenas controla iterações

---

### 7.2.4. Detecção de Erros Semânticos

O analisador implementa tratamento de erros através da classe `SemanticException`.

**Tipos de erros detectados:**

- Variável não declarada
- Variável redeclarada no mesmo escopo
- Variável não inicializada
- Tipos incompatíveis em operações
- Divisão por zero literal
- Uso fora do escopo
- Condição não-lógica em estruturas de controle
- Operadores aplicados a tipos incorretos
- Limites de laço não-numéricos
- Índice de lista não-numérico

**Formato da mensagem:**

```
[Linha N] Erro semântico: descrição_do_erro
```

**Exemplos de mensagens:**

- `variável 'x' não foi declarada`
- `variável 'y' já foi declarada na linha 5`
- `variável 'z' pode não estar inicializada`
- `tipo incompatível: esperado 'numero', mas expressão retorna 'texto'`
- `divisão por zero detectada`
- `operador '+' requer tipos numéricos ou texto`
- `condição do 'se' deve ser lógica, mas é 'numero'`

---

## 7.3. Logs de Execução

O analisador semântico gera **3 tipos de arquivos de log** em `testes/logs_execucao/`:

### 7.3.1. `tabela_simbolos.txt`

Contém a tabela de símbolos completa de cada execução bem-sucedida.

**Formato:**

```
====================================================================================================
TABELA DE SÍMBOLOS - arquivo.phy
Data/Hora: 2025-01-15T16:30:15.123456
====================================================================================================

Valor                | Tipo do Token   | Categoria  | Tipo       | Usada  | Qtd Parâmetros
----------------------------------------------------------------------------------------------------
[símbolos listados aqui]
====================================================================================================
```

**Informações registradas:**

- Nome do arquivo analisado
- Timestamp da execução
- Todos os símbolos encontrados no programa
- Ordenação: funções, variáveis, literais (na ordem de aparição)

---

### 7.3.2. `erros_semanticos.txt`

Registra detalhadamente todos os erros semânticos encontrados.

**Formato:**

```
================================================================================
ERRO SEMÂNTICO DETECTADO
Arquivo: arquivo.phy
Data/Hora: 2025-01-15T16:45:22.123456
Linha: N
================================================================================

Descrição do erro:
[mensagem detalhada do erro]

================================================================================
```

**Conteúdo:**

- Nome do arquivo com erro
- Timestamp da detecção
- Linha exata do erro
- Descrição completa e clara do problema

---

### 7.3.3. `execucoes_semantico.txt`

Histórico resumido de todas as execuções do analisador semântico.

**Formato:**

```
[2025-01-15T16:30:15.123456] Arquivo: prog1.phy | Status: SUCESSO | Detalhes: 7 símbolos na tabela.
[2025-01-15T16:45:22.123456] Arquivo: prog2.phy | Status: ERRO SEMÂNTICO | Detalhes: Linha 5: variável não declarada
```

**Informações por linha:**

- Timestamp da execução
- Nome do arquivo processado
- Status: `SUCESSO`, `ERRO LÉXICO`, `ERRO SINTÁTICO`, ou `ERRO SEMÂNTICO`
- Detalhes: quantidade de símbolos (sucesso) ou descrição do erro

---

## 7.4. Como Executar

### 7.4.1. Executar o Analisador Semântico

Com o Python 3 instalado e o repositório clonado, execute:

```bash
python src/semantico.py <caminho_do_arquivo.phy>
```

**Exemplo:**

```bash
python src/semantico.py testes/pseudocodigos/prog1_correto.phy
```

---

### 7.4.2. Saída em Caso de Sucesso

```
================================================================================
ANALISADOR SEMÂNTICO - PHYSIO LANG
================================================================================

Analisando arquivo: testes/pseudocodigos/prog1_correto.phy
--------------------------------------------------------------------------------

[1/3] Executando análise léxica...
✓ Análise léxica concluída: 55 tokens encontrados.

[2/3] Executando análise sintática...
✓ Análise sintática concluída: 7 instruções.

[3/3] Executando análise semântica...
✓ Análise semântica concluída com sucesso!

================================================================================
ANÁLISE CONCLUÍDA COM SUCESSO
================================================================================

📊 Estatísticas:
   - Tokens processados: 55
   - Instruções na AST: 7
   - Símbolos na tabela: 7

📁 Arquivos gerados:
   - Tabela de Símbolos: testes/logs_execucao/tabela_simbolos.txt
   - Log de execução: testes/logs_execucao/execucoes_semantico.txt

====================================================================================================
TABELA DE SÍMBOLOS
====================================================================================================
[tabela impressa no console]
====================================================================================================
```

---

### 7.4.3. Saída em Caso de Erro Semântico

```
================================================================================
ANALISADOR SEMÂNTICO - PHYSIO LANG
================================================================================

Analisando arquivo: testes/pseudocodigos/prog_erro.phy
--------------------------------------------------------------------------------

[1/3] Executando análise léxica...
✓ Análise léxica concluída: 42 tokens encontrados.

[2/3] Executando análise sintática...
✓ Análise sintática concluída: 5 instruções.

[3/3] Executando análise semântica...

✗ ERRO SEMÂNTICO DETECTADO
   Linha: 8
   Descrição: variável 'resultado' não foi declarada

📁 Erro registrado em: testes/logs_execucao/erros_semanticos.txt
================================================================================
```

---

### 7.4.4. Saída em Caso de Erro em Fases Anteriores

Se houver erro léxico ou sintático, o analisador semântico não será executado:

**Erro Léxico:**

```
✗ ERRO LÉXICO DETECTADO
   Caractere não reconhecido '@' na linha 5
```

**Erro Sintático:**

```
✗ ERRO SINTÁTICO DETECTADO
   Linha: 12
   Descrição: Esperado DELIMITADOR_FECHA_BLOCO, encontrado EOF
```

---

### 7.4.5. Pipeline Completo de Execução

O analisador semântico executa automaticamente todas as fases anteriores:

```
1. Análise Léxica    (lexer.py)
        ↓
2. Análise Sintática (parser.py)
        ↓
3. Análise Semântica (semantico.py)
        ↓
    Sucesso: Tabela de Símbolos gerada
```

**Observações:**

- Qualquer erro em uma fase interrompe o pipeline
- Logs são gerados independentemente do resultado
- Arquivos de log são incrementais (não sobrescrevem execuções anteriores)

# 8. Gerador de Código

# 8. Gerador de Código

## 8.1. Introdução

O Gerador de Código é o componente final do compilador Physio Lang e atua como um _transpiler_ que converte a Árvore Sintática Abstrata (AST) validada em código JavaScript.

A escolha do JavaScript como linguagem alvo permite que programas escritos em Physio Lang sejam executados em ambientes web (navegadores) e servidores (Node.js), o que facilita a integração com interfaces de reabilitação e simuladores de hardware.

## 8.2. Arquitetura do Gerador

O gerador está implementado no arquivo `src/codegen.py` e utiliza a classe `GeradorCodigo`. Sua arquitetura é baseada em dois pilares principais:

- **Padrão Visitor**: Assim como o analisador semântico, o gerador percorre a AST nó a nó, emitindo o código equivalente em JavaScript para cada estrutura encontrada.
- **Injeção de Runtime**: O código gerado não contém apenas a lógica do usuário, mas também uma biblioteca padrão (runtime) embutida, que lida com I/O, simulação de sensores e funções utilitárias.

### 8.2.1. Estrutura da Classe `GeradorCodigo`

- `__init__`: Inicializa buffers de saída, controle de indentação e contadores de variáveis temporárias.
- `gerar_javascript(ast)`: Método principal que orquestra a geração, injeta o runtime e encapsula o programa do usuário.
- `emitir(codigo)`: Escreve linhas de código respeitando a indentação atual.
- `gerar_temp()`: Cria variáveis temporárias (`_t0`, `_t1`, …) para expressões complexas.
- `visitar(no)`: Encaminha o nó da AST para o método de geração apropriado.

## 8.3. Ambiente de Execução (Runtime)

Para garantir que comandos específicos da linguagem Physio (como `ler`, `ler_sensor`) funcionem em JavaScript, o gerador insere automaticamente um bloco de funções nativas no início do arquivo gerado.

### 8.3.1. Funções Injetadas

| Função Physio     | Implementação JS       | Descrição                                                  |
| ----------------- | ---------------------- | ---------------------------------------------------------- |
| `mostrar(msg)`    | `console.log(msg)`     | Exibe mensagens no console.                                |
| `ler(msg)`        | `async function`       | Simula entrada de dados (valor fixo ou `prompt`).          |
| `ler_sensor()`    | `window.RehabHardware` | Lê de um objeto global ou gera valor aleatório (fallback). |
| `adicionar(l, i)` | `lista.push(item)`     | Adiciona item a uma lista.                                 |
| `remover(l)`      | `lista.pop()`          | Remove e retorna o último item da lista.                   |
| `tamanho(obj)`    | `obj.length`           | Retorna tamanho de listas ou strings.                      |
| `esperar(s)`      | `Date.now() loop`      | Implementa espera ativa em segundos.                       |

Todo o código do usuário é envolvido em:

```js
async function main() { ... }
```

permitindo o uso de `await` em operações de I/O

Para entender mais sobre as funções nativas da linguagem Physio Lang, visite a [documentação da linguagem](documentacao-linguagem.md).

## 8.4. Estratégias de Tradução

O gerador aplica regras diretas de tradução entre Physio Lang e JavaScript.

### 8.4.1. Variáveis e Atribuições

**Physio:**

```
numero x = 10
```

**JS Gerado:**

```js
let x = 10;
```

Se a inicialização for omitida, valores padrão são aplicados:

- números → `0`
- texto → `""`
- outros tipos → `null`

### 8.4.2. Estruturas de Controle

A sintaxe é ajustada, mantendo a semântica.

- **Se/Senão** → `if (...) { ... } else { ... }`
- **Enquanto** → `while (...) { ... }`
- **Para** → laço estilo C

**Physio:**

```
para i de 0 ate 10 { ... }
```

**JS Gerado:**

```js
for (let i = 0; i < 10; i++) { ... }
```

### 8.4.3. Expressões

Expressões são decompostas usando temporários para manter precedência e facilitar debug.

#### Operadores Mapeados:

- `e` → `&&`
- `ou` → `||`
- `==` → `===`
- `!=` → `!==`
- `nao` → `!`

#### Exemplo

**Physio:**

```
x = (a + b) * c
```

**JS Gerado:**

```js
var _t0 = a + b;
var _t1 = _t0 * c;
x = _t1;
```

## 8.5. Como Executar

O gerador pode ser executado via terminal, apontando para um arquivo `.phy`.
Ele gera tokens, cria a AST e, por fim, transpila para JavaScript.

### Comando

```bash
cd src/
python codegen.py <caminho_do_arquivo.phy>
```

### Saída

O arquivo JavaScript é salvo em:

```
testes/logs_execucao/codigo_gerado.js
```

## Exemplo de Código Gerado

### Entrada Physio:

```
numero x = 10
se x > 5 {
    mostrar("Maior")
}
```

### Saída JS (simplificada):

```js
// ... [Runtime injetado acima] ...

// --- Programa do Usuário ---
async function main() {
  let x = 10;
  var _t0 = x > 5;
  if (_t0) {
    mostrar("Maior");
  }
}

// Executar
main().catch(console.error);
```

---

# 10. Integração com o Vibe Coding (IA)

Esta seção descreve como o compilador Physio Lang se integra com o **assistente de IA conversacional** da IDE RehabSense, permitindo que terapeutas gerem código automaticamente através de descrições em linguagem natural.

## 10.1. Arquitetura da Integração

A integração segue uma arquitetura de **três camadas**:

```
┌──────────────────────────────┐
│  IDE RehabSense (Frontend)     │
│  - Editor de código              │
│  - Chat com assistente IA       │
│  - Interface de visualização    │
└───────────┬──────────────────┘
             │ HTTP/REST API
             │
┌────────────┴──────────────────┐
│  Assistente IA (LangGraph)     │
│  - Interpretação de linguagem  │
│    natural                       │
│  - Geração de código Physio    │
│  - Validação com compilador    │
└────────────┬──────────────────┘
             │ Funções Python
             │
┌────────────┴──────────────────┐
│  Compilador Physio Lang        │
│  - lexer.py                    │
│  - parser.py                   │
│  - semantic.py                 │
│  - codegen.py                  │
└──────────────────────────────┘
```

## 10.2. API de Compilação

O compilador expõe endpoints REST através do **FastAPI** que permitem validação de código gerado pela IA.

### 10.2.1. Endpoint Principal

**POST** `/api/compile`

Compila código Physio Lang e retorna diagnósticos.

**Request Body:**

```json
{
  "code": "numero x = 10\nse x > 5 {\n  mostrar('Maior')\n}",
  "validate_only": false,
  "include_ast": false,
  "include_symbols": false
}
```

**Parâmetros:**

- `code` (string, obrigatório): Código Physio Lang a ser compilado
- `validate_only` (boolean, opcional): Se `true`, apenas valida sem gerar código JavaScript
- `include_ast` (boolean, opcional): Incluir AST na resposta
- `include_symbols` (boolean, opcional): Incluir tabela de símbolos na resposta

**Response (Sucesso - 200):**

```json
{
  "status": "success",
  "phase": "codegen",
  "tokens": 15,
  "ast_nodes": 4,
  "symbols": 2,
  "generated_code": "async function main() {\n  let x = 10;\n  var _t0 = x > 5;\n  if (_t0) {\n    mostrar('Maior');\n  }\n}\nmain();",
  "diagnostics": []
}
```

**Response (Erro Semântico - 200):**

```json
{
  "status": "error",
  "phase": "semantic",
  "error_type": "SemanticError",
  "message": "[Linha 2] Erro semântico: variável 'y' não foi declarada",
  "line": 2,
  "diagnostics": [
    {
      "severity": "error",
      "message": "variável 'y' não foi declarada",
      "line": 2,
      "phase": "semantic"
    }
  ]
}
```

### 10.2.2. Funções Chamadas pela IA

O assistente IA chama as seguintes funções internas do compilador:

| Função                    | Módulo        | Propósito                        |
| ------------------------- | ------------- | -------------------------------- |
| `obter_tokens(codigo)`    | `lexer.py`    | Tokenização do código gerado     |
| `parse(tokens)`           | `parser.py`   | Geração de AST                   |
| `analisar_semantica(ast)` | `semantic.py` | Validação semântica              |
| `gerar_codigo(ast)`       | `codegen.py`  | Geração de JavaScript (opcional) |

**Fluxo de validação**:

```python
# Pseudo-código da integração
def validate_ai_generated_code(code: str) -> dict:
    try:
        # Fase 1: Análise léxica
        tokens = obter_tokens(code)

        # Fase 2: Análise sintática
        ast = parse(tokens)

        # Fase 3: Análise semântica
        tabela_simbolos = analisar_semantica(ast)

        # Código válido!
        return {
            "status": "success",
            "diagnostics": []
        }
    except LexicalException as e:
        return {
            "status": "error",
            "phase": "lexical",
            "message": str(e),
            "diagnostics": [create_diagnostic(e)]
        }
    except SyntaxError as e:
        return {
            "status": "error",
            "phase": "syntax",
            "message": str(e),
            "diagnostics": [create_diagnostic(e)]
        }
    except SemanticException as e:
        return {
            "status": "error",
            "phase": "semantic",
            "message": str(e),
            "diagnostics": [create_diagnostic(e)]
        }
```

## 10.3. Fluxo IDE → IA → Compilador

Fluxo completo de interação entre usuário, IA e compilador:

### Passo 1: Usuário Descreve Atividade

**Usuário (via chat da IDE)**:

```
Crie uma atividade de preensão com 3 repetições para o paciente @João
```

### Passo 2: IA Gera Código Physio Lang

**Assistente IA (LangGraph)**:

```python
# IA processa a descrição e gera código
generated_code = """
nome_atividade = "Exercício de Preensão"
paciente = "João"

iniciar_rotina(nome_atividade, 60)

para i de 1 ate 3 {
    mostrar("Repetição " + i)
    forca = ler_sensor("pressao")
    registrar_dado("grip", forca)
    esperar(2)
}

gerar_relatorio(paciente)
"""
```

### Passo 3: IA Valida Código com Compilador

**Assistente IA chama API**:

```python
import httpx

response = httpx.post(
    "http://localhost:8000/api/compile",
    json={
        "code": generated_code,
        "validate_only": True,
        "include_symbols": False
    }
)

result = response.json()

if result["status"] == "success":
    # Código válido! Enviar para IDE
    send_to_ide(generated_code)
else:
    # Erro detectado! IA corrige e tenta novamente
    error_msg = result["message"]
    corrected_code = ai_fix_code(generated_code, error_msg)
    # ... tentar novamente
```

### Passo 4: Código é Exibido na IDE

**IDE RehabSense**:

- Código validado é inserido no editor
- Terapeuta pode revisar e editar
- Botão "Executar" compila e roda o código

### Passo 5: Execução Final

**Usuário clica em "Executar"**:

```
IDE → POST /api/compile (validate_only=false)
    → Compilador gera JavaScript
    → JavaScript é executado no navegador
    → Resultados exibidos na IDE
```

## 10.4. Formato de Resposta

### 10.4.1. Diagnósticos (Diagnostics)

Todos os erros e avisos são retornados no formato **Diagnostics**, compatível com protocolos de editores (ex: Language Server Protocol).

**Estrutura de um Diagnostic**:

```typescript
interface Diagnostic {
  severity: "error" | "warning" | "info";
  message: string;
  line: number;
  column?: number;
  phase: "lexical" | "syntax" | "semantic" | "codegen";
}
```

**Exemplo de Lista de Diagnósticos**:

```json
[
  {
    "severity": "error",
    "message": "variável 'x' não foi declarada",
    "line": 5,
    "phase": "semantic"
  },
  {
    "severity": "warning",
    "message": "variável 'y' declarada mas nunca usada",
    "line": 3,
    "phase": "semantic"
  }
]
```

### 10.4.2. AST Simplificada (Opcional)

Quando `include_ast: true`, a resposta inclui uma versão simplificada da AST:

```json
{
  "status": "success",
  "ast": {
    "type": "Programa",
    "children": [
      {
        "type": "Declaracao",
        "var_type": "numero",
        "identifier": "x",
        "value": {"type": "Literal", "value": 10}
      },
      {
        "type": "Se",
        "condition": {"type": "ExpressaoBinaria", "op": ">"},
        "then_block": [...]
      }
    ]
  }
}
```

### 10.4.3. Tabela de Símbolos (Opcional)

Quando `include_symbols: true`, retorna a tabela de símbolos:

```json
{
  "status": "success",
  "symbols": [
    {
      "name": "x",
      "type": "numero",
      "category": "var",
      "initialized": true,
      "used": true,
      "scope": "global"
    },
    {
      "name": "mostrar",
      "type": "func",
      "category": "func",
      "params": 1
    }
  ]
}
```

## 10.5. Benefícios da Integração

1. **Validação Instantânea**: IA valida código gerado antes de mostrar ao usuário
2. **Feedback Imediato**: Erros são detectados e corrigidos pela IA automaticamente
3. **Consistência**: Código gerado sempre segue gramática e semântica da linguagem
4. **Produção Acelerada**: Terapeutas criam atividades complexas em segundos
5. **Aprendizado**: Código gerado serve como exemplo de boas práticas

---

# 11. Testes do Compilador

O compilador possui uma suíte completa de testes que valida todas as fases de compilação, incluindo casos positivos (código válido) e negativos (código com erros).

## 11.1. Testes Positivos

Testes positivos verificam que código válido é compilado corretamente através de todas as fases.

### 11.1.1. Localização

Arquivos de teste positivo estão localizados em:

- `testes/pseudocodigos/` - Exemplos de código válido
- `testes/testes_validos/` - Testes formais que devem compilar

### 11.1.2. Exemplos de Testes Positivos

**`testes/pseudocodigos/exemplo1.phy`** - Verificação de pontuação:

```phy
numero pontuacao_corte = 75.5
numero pontuacao_paciente = 82

se (pontuacao_paciente >= pontuacao_corte e pontuacao_paciente <= 100) {
    mostrar("Paciente atingiu a pontuação esperada.")
} senao {
    mostrar("Recomendar exercícios adicionais.")
}
```

**`testes/testes_validos/teste1.phy`** - Atividade completa com múltiplas etapas:

```phy
nome_atividade = "Exercício de Preensão com Bolinha de Borracha"
paciente = "Mateus"

iniciar_rotina(nome_atividade, 60)
para i de 1 ate 3 {
    forca = ler_sensor("pressao")
    registrar_dado("grip_power", forca)
    esperar(2)
}
gerar_relatorio(paciente)
```

### 9.1.3. Critérios de Sucesso

Um teste positivo é considerado bem-sucedido quando:

- ✅ Análise léxica completa sem erros
- ✅ Análise sintática completa sem erros
- ✅ Análise semântica completa sem erros
- ✅ Geração de código JavaScript bem-sucedida
- ✅ Tabela de símbolos gerada corretamente

## 9.2. Testes Negativos

Testes negativos verificam que erros são detectados corretamente em cada fase.

### 9.2.1. Localização

Arquivos de teste negativo estão localizados em:

- `testes/testes_invalidados/` - Testes com erros intencionais
- `testes/exemplo*_erro.phy` - Exemplos específicos com erros

### 9.2.2. Tipos de Erros Testados

#### Erros Léxicos

- **`testes/testes_invalidados/teste1.phy`**: Caractere não reconhecido
- **`testes/testes_invalidados/teste2.phy`**: String não terminada
- **`testes/testes_invalidados/teste3.phy`**: Número malformado

#### Erros Sintáticos

- **`testes/exemplo1_menor_tres_erro.phy`**: Falta de operador entre condições
- **`testes/exemplo1_menor_tres_erro.phy`**: Blocos não fechados
- **`testes/exemplo2_pa_erro.phy`**: Estrutura de laço malformada

#### Erros Semânticos

- **`testes/testes_invalidados/teste4.phy`**: Variável não declarada
- **`testes/testes_invalidados/teste5.phy`**: Tipo incompatível
- **`testes/testes_invalidados/teste6.phy`**: Variável não inicializada

### 9.2.3. Critérios de Sucesso

Um teste negativo é considerado bem-sucedido quando:

- ✅ Erro é detectado na fase apropriada
- ✅ Mensagem de erro é clara e informativa
- ✅ Linha do erro é reportada corretamente
- ✅ Pipeline é interrompido após detecção do erro

## 11.3. Testes Automatizados

O compilador oferece suporte para **testes automatizados** através de scripts Python que executam toda a suíte de testes e validam os resultados.

### 11.3.1. Estrutura de Testes

O sistema de testes é organizado da seguinte forma:

```
testes/
├── run_all_tests.py          # Script principal de testes
├── test_lexer.py             # Testes unitários do lexer
├── test_parser.py            # Testes unitários do parser
├── test_semantic.py          # Testes unitários do semântico
├── test_codegen.py           # Testes unitários do gerador
├── test_integration.py       # Testes de integração completa
└── __init__.py
```

### 11.3.2. Execução de Testes com pytest

**Instalar pytest** (caso ainda não tenha):

```bash
pip install pytest pytest-cov
```

**Executar todos os testes**:

```bash
# No diretório raiz do projeto
pytest testes/ -v
```

**Executar testes com cobertura**:

```bash
pytest testes/ --cov=src --cov-report=html
```

**Executar apenas testes de uma fase específica**:

```bash
pytest testes/test_lexer.py -v       # Apenas lexer
pytest testes/test_semantic.py -v    # Apenas semântico
```

### 11.3.3. Exemplo de Teste Unitário

**Arquivo: `testes/test_lexer.py`**

```python
import pytest
import sys
import os

# Adicionar src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from lexer import obter_tokens, LexicalException

class TestLexer:
    def test_tokenize_simple_declaration(self):
        """Testa tokenização de declaração simples"""
        codigo = "numero x = 10"
        tokens = obter_tokens(codigo)

        assert len(tokens) == 4
        assert tokens[0].tipo == "TIPO_NUMERO"
        assert tokens[1].tipo == "IDENTIFICADOR"
        assert tokens[1].valor == "x"
        assert tokens[2].tipo == "OPERADOR_ATRIBUICAO"
        assert tokens[3].tipo == "NUMERO"
        assert tokens[3].valor == 10

    def test_tokenize_invalid_character(self):
        """Testa detecção de caractere inválido"""
        codigo = "numero x = 10 & 5"

        with pytest.raises(LexicalException) as exc_info:
            obter_tokens(codigo)

        assert "Caractere não reconhecido '&'" in str(exc_info.value)

    def test_tokenize_unterminated_string(self):
        """Testa detecção de string não terminada"""
        codigo = 'nome = "João'

        with pytest.raises(LexicalException) as exc_info:
            obter_tokens(codigo)

        assert "String não terminada" in str(exc_info.value)
```

### 11.3.4. Script de Execução Manual

Para executar testes sem pytest (script customizado):

**Arquivo: `testes/run_all_tests.py`**

```python
import os
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from lexer import obter_tokens
from parser import parse
from semantic import analisar_semantica
from codegen import gerar_codigo

def run_test_file(filepath: str) -> dict:
    """Executa compilação completa de um arquivo de teste"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            codigo = f.read()

        # Pipeline completo
        tokens = obter_tokens(codigo)
        ast = parse(tokens)
        tabela = analisar_semantica(ast)
        js_code = gerar_codigo(ast)

        return {
            "status": "PASS",
            "file": filepath,
            "tokens": len(tokens),
            "symbols": len(tabela.simbolos)
        }
    except Exception as e:
        return {
            "status": "FAIL",
            "file": filepath,
            "error": str(e)
        }

def main():
    test_dir = Path("testes/testes_validos")
    results = []

    print("="*80)
    print("EXECUTANDO TESTES AUTOMATIZADOS")
    print("="*80)

    for test_file in test_dir.glob("*.phy"):
        print(f"\nTestando: {test_file.name}...", end=" ")
        result = run_test_file(str(test_file))
        results.append(result)

        if result["status"] == "PASS":
            print("✅ PASS")
        else:
            print(f"❌ FAIL: {result['error']}")

    # Sumário
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = len(results) - passed

    print("\n" + "="*80)
    print(f"RESUMO: {passed} PASSOU | {failed} FALHOU | {len(results)} TOTAL")
    print("="*80)

    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
```

**Executar**:

```bash
python testes/run_all_tests.py
```

### 11.3.5. Integração Contínua (CI/CD)

Os testes automatizados podem ser integrados a pipelines CI/CD:

**Exemplo: GitHub Actions** (`.github/workflows/tests.yml`)

```yaml
name: Testes do Compilador

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Set up Python 3.11
        uses: actions/setup-python@v4
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: |
          pip install pytest pytest-cov

      - name: Run tests
        run: |
          pytest testes/ -v --cov=src --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

## 11.4. Logs de Execução

Todos os testes geram logs detalhados em `testes/logs_execucao/`:

### Arquivos de Log Gerados

1. **`tokens.txt`** - Lista completa de tokens gerados
2. **`erros.txt`** - Erros léxicos detectados
3. **`arvore_sintatica.txt`** - Árvore sintática gerada
4. **`tabela_simbolos.txt`** - Tabela de símbolos após análise semântica
5. **`erros_semanticos.txt`** - Erros semânticos detectados
6. **`codigo_gerado.js`** - Código JavaScript gerado
7. **`execucoes.txt`** - Histórico de execuções do lexer
8. **`execucoes_parser.txt`** - Histórico de execuções do parser
9. **`execucoes_semantico.txt`** - Histórico de execuções do analisador semântico

## 11.5. tokens.txt

Arquivo que contém a lista completa de tokens gerados pelo analisador léxico.

### Formato

```
--- Análise de SUCESSO: arquivo.phy (timestamp) ---
(TIPO_NUMERO numero 1)
(IDENTIFICADOR x 1)
(OPERADOR_ATRIBUICAO = 1)
(NUMERO 10 1)
...
```

### Exemplo Real

```
--- Análise de SUCESSO: testes/pseudocodigos/exemplo1.phy (2025-10-29T17:21:19.857275) ---
(TIPO_NUMERO numero 3)
(IDENTIFICADOR pontuacao_corte 3)
(OPERADOR_ATRIBUICAO = 3)
(NUMERO 75.5 3)
(PALAVRA_SE se 6)
(DELIMITADOR_ABRE_PARENTESES ( 6)
...
```

### Uso

- Verific ar tokenização correta
- Debug de problemas léxicos
- Análise de estrutura do código fonte

## 11.6. erros.txt

Arquivo que registra todos os erros léxicos detectados durante a análise.

### Formato

```
--- Análise com ERRO: arquivo.phy (timestamp) ---
Erro: Descrição do erro na linha N
================================================================================
```

### Exemplo Real

```
--- Análise com ERRO: testes/pseudocodigos/exemplo4.phy (2025-10-29T17:21:57.378347) ---
Erro: Caractere não reconhecido '&' na linha 8
================================================================================

--- Análise com ERRO: testes/pseudocodigos/exemplo5.phy (2025-10-29T17:22:01.735003) ---
Erro: String não terminada na linha 7
================================================================================
```

### Tipos de Erros Registrados

- Caracteres não reconhecidos
- Strings não terminadas
- Números malformados
- Outros erros léxicos

## 11.7. arvore_sintatica.txt

Arquivo que contém a representação textual da Árvore Sintática Abstrata (AST) gerada pelo parser.

### Formato

```
--- AST do arquivo: caminho/arquivo.phy (timestamp) ---
Programa:
  Declaracao: tipo identificador
    Expressao: ...
  Se:
    Condição:
      ExpressaoBinaria: operador
        ...
    Bloco Se:
      ...
================================================================================
```

### Exemplo Real

```
--- AST do arquivo: .\testes\exemplo1_menor_tres.phy (2025-11-17T17:54:03.554136) ---
Programa:
  Declaracao: numero a
    ChamadaFuncao: ler
  Declaracao: numero b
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
================================================================================
```

### Uso

- Verificar estrutura sintática gerada
- Debug de problemas de parsing
- Análise de hierarquia do programa
- Validação de construção da AST

---

# 10. Exemplos de Entrada/Saída

Esta seção apresenta exemplos práticos de código Physio Lang e sua correspondente saída em cada fase do compilador.

## 10.1. Exemplo Completo: Programa Simples

### Entrada (Código Fonte)

```phy
numero x = 10
se x > 5 {
    mostrar("Maior")
}
```

### Saída Fase 1: Tokens

```
(TIPO_NUMERO numero 1)
(IDENTIFICADOR x 1)
(OPERADOR_ATRIBUICAO = 1)
(NUMERO 10 1)
(PALAVRA_SE se 2)
(IDENTIFICADOR x 2)
(OPERADOR_RELACIONAL > 2)
(NUMERO 5 2)
(DELIMITADOR_ABRE_BLOCO { 2)
(PROCEDIMENTO_MOSTRAR mostrar 3)
(DELIMITADOR_ABRE_PARENTESES ( 3)
(TEXTO Maior 3)
(DELIMITADOR_FECHA_PARENTESES ) 3)
(DELIMITADOR_FECHA_BLOCO } 4)
```

### Saída Fase 2: AST

```
Programa:
  Declaracao: numero x
    Literal: 10 (numero)
  Se:
    Condição:
      ExpressaoBinaria: >
        Identificador: x
        Literal: 5 (numero)
    Bloco Se:
      ChamadaFuncao: mostrar
        Literal: Maior (texto)
```

### Saída Fase 3: Tabela de Símbolos

```
====================================================================================================
TABELA DE SÍMBOLOS
====================================================================================================
Valor                | Tipo do Token   | Categoria  | Tipo       | Usada  | Qtd Parâmetros
----------------------------------------------------------------------------------------------------
mostrar              | FUNC            | func       | -          | Sim    | 1
x                    | ID              | var        | numero     | Sim    | -
10                   | NUM             | literal    | numero     | Sim    | -
5                    | NUM             | literal    | numero     | Sim    | -
Maior                | TEXTO           | literal    | texto      | Sim    | -
====================================================================================================
```

### Saída Fase 4: Código JavaScript

```javascript
// Runtime injetado
function mostrar(msg) {
  console.log(msg);
}
async function ler(msg) {
  /* ... */
}
// ... outras funções runtime

// Programa do Usuário
async function main() {
  let x = 10;
  var _t0 = x > 5;
  if (_t0) {
    mostrar("Maior");
  }
}

main().catch(console.error);
```

## 12.2. Exemplo: Programa com Laço

### Entrada

```phy
para i de 1 ate 3 {
    mostrar("Repetição " + i)
}
```

### Saída: AST

```
Programa:
  Para: i
    De:
      Literal: 1 (numero)
    Até:
      Literal: 3 (numero)
    Bloco:
      ChamadaFuncao: mostrar
        ExpressaoBinaria: +
          Literal: Repetição  (texto)
          Identificador: i
```

### Saída: JavaScript

```javascript
async function main() {
  for (let i = 1; i < 3; i++) {
    var _t0 = "Repetição " + i;
    mostrar(_t0);
  }
}
```

## 12.3. Exemplo: Erro Semântico

### Entrada (com erro)

```phy
numero x = "texto"
```

### Saída: Erro

```
[Linha 1] Erro semântico: tipo incompatível: esperado 'numero', mas expressão retorna 'texto'
```

### Log em erros_semanticos.txt

```
================================================================================
ERRO SEMÂNTICO DETECTADO
Arquivo: teste.phy
Data/Hora: 2025-01-15T16:45:22.123456
Linha: 1
================================================================================

Descrição do erro:
tipo incompatível: esperado 'numero', mas expressão retorna 'texto'

================================================================================
```

---

# 13. Como Estender a Linguagem

Esta seção descreve como adicionar novas funcionalidades à linguagem Physio Lang, incluindo novos operadores, estruturas de controle, tipos de dados e funções nativas.

## 13.1. Adicionar Nova Palavra Reservada

### Passo 1: Atualizar Lexer

Em `src/lexer.py`, adicione a palavra reservada no dicionário `palavras_reservadas`:

```python
palavras_reservadas = {
    # ... existentes ...
    "nova_palavra": "PALAVRA_NOVA",
}
```

### Passo 2: Atualizar Parser

Em `src/parser.py`, adicione o token no início do arquivo e crie a regra gramatical correspondente:

```python
def parse_nova_estrutura(self):
    self.consume('PALAVRA_NOVA')
    # ... implementação ...
```

### Passo 3: Atualizar Analisador Semântico

Em `src/semantic.py`, adicione método visitante se necessário:

```python
def visitar_NovaEstrutura(self, no):
    # ... validações semânticas ...
```

### Passo 4: Atualizar Gerador de Código

Em `src/codegen.py`, adicione método de geração:

```python
def visitar_NovaEstrutura(self, no):
    # ... geração de código JavaScript ...
```

## 11.2. Adicionar Novo Operador

### Exemplo: Operador `**` (potência)

1. **Lexer**: Adicione `"**": "OPERADOR_POTENCIA"` em `simbolos`
2. **Parser**: Adicione precedência na hierarquia de expressões
3. **Semântico**: Valide tipos (apenas números)
4. **Codegen**: Gere `Math.pow(esquerda, direita)`

## 11.3. Adicionar Nova Função Nativa

### Exemplo: Função `arredondar(numero)`

1. **Lexer**: Adicione `"arredondar": "FUNCAO_ARREDONDAR"` em `palavras_reservadas`
2. **Parser**: Já suporta chamadas de função genéricas
3. **Semântico**: Valide que argumento é `numero`
4. **Codegen**: Gere `Math.round(valor)`
5. **Runtime**: Adicione função no runtime JavaScript se necessário

## 11.4. Adicionar Novo Tipo de Dado

### Exemplo: Tipo `data`

1. **Lexer**: Adicione `"data": "TIPO_DATA"` em `palavras_reservadas`
2. **Parser**: Adicione suporte em `parse_declaracao_tipada()`
3. **Semântico**: Adicione validações específicas do tipo
4. **Codegen**: Gere `Date` em JavaScript

## 11.5. Adicionar Nova Estrutura de Controle

### Exemplo: Estrutura `repita-ate`

1. **Lexer**: Adicione `"repita"` e `"ate"` como palavras reservadas
2. **Parser**: Crie classe `RepitaAte` e método `parse_repita_ate()`
3. **Semântico**: Valide que condição é lógica
4. **Codegen**: Gere `do { ... } while (!condicao)`

## 11.6. Checklist de Extensão

Ao adicionar qualquer funcionalidade, certifique-se de:

- [ ] Atualizar lexer com novos tokens
- [ ] Atualizar parser com novas regras gramaticais
- [ ] Atualizar analisador semântico com validações
- [ ] Atualizar gerador de código com tradução
- [ ] Adicionar testes positivos
- [ ] Adicionar testes negativos (se aplicável)
- [ ] Atualizar documentação da linguagem
- [ ] Atualizar runtime JavaScript (se necessário)

---

# 12. Decisões Técnicas Fundamentais

Esta seção documenta as decisões arquiteturais e técnicas fundamentais tomadas durante o desenvolvimento do compilador.

## 12.1. Escolha de Python como Linguagem de Implementação

**Decisão**: Implementar o compilador em Python 3.11+

**Justificativa**:

- Sintaxe clara e legível facilita manutenção
- Estruturas de dados nativas (listas, dicionários) simplificam implementação
- Facilita integração com backend FastAPI
- Comunidade ativa e bibliotecas disponíveis

**Alternativas consideradas**: Java, C++, TypeScript

## 12.2. JavaScript como Linguagem Alvo

**Decisão**: Transpilar para JavaScript em vez de código de máquina ou bytecode

**Justificativa**:

- Execução imediata em navegadores web
- Integração natural com IDE web
- Facilita simulação de hardware via JavaScript
- Não requer compilação adicional

**Alternativas consideradas**: WebAssembly, Python, C

## 12.3. Padrão Visitor para Análise Semântica e Geração

**Decisão**: Utilizar Visitor Pattern para percorrer a AST

**Justificativa**:

- Separação clara de responsabilidades
- Facilita adicionar novas análises sem modificar nós da AST
- Código mais organizado e manutenível
- Permite múltiplos visitantes (semântico, gerador)

**Alternativas consideradas**: Pattern Matching, Switch/Case

## 12.4. Parsing Recursivo Descendente

**Decisão**: Implementar parser recursivo descendente manual em vez de gerador de parser

**Justificativa**:

- Controle total sobre tratamento de erros
- Mensagens de erro mais claras e específicas
- Facilita debugging e manutenção
- Não requer dependências externas

**Alternativas consideradas**: PLY (Lex-Yacc), ANTLR, LALR

## 12.5. Tipagem Dinâmica com Suporte a Tipagem Explícita

**Decisão**: Permitir tipagem dinâmica mas suportar declarações explícitas

**Justificativa**:

- Facilita uso por não-programadores (terapeutas)
- Mantém flexibilidade da linguagem
- Tipagem explícita permite validação mais rigorosa
- Equilibra usabilidade e segurança de tipos

**Alternativas consideradas**: Tipagem estática obrigatória, Tipagem dinâmica pura

## 12.6. Geração de Variáveis Temporárias para Expressões

**Decisão**: Decompor expressões complexas em variáveis temporárias

**Justificativa**:

- Facilita debugging do código gerado
- Mantém precedência de operadores corretamente
- Código JavaScript mais legível
- Facilita otimizações futuras

**Alternativas consideradas**: Geração direta inline, Otimização de expressões

## 12.7. Injeção de Runtime no Código Gerado

**Decisão**: Incluir funções runtime diretamente no código JavaScript gerado

**Justificativa**:

- Código gerado é autocontido
- Não requer bibliotecas externas
- Facilita execução standalone
- Simplifica distribuição

**Alternativas consideradas**: Biblioteca externa, Import de módulos

## 12.8. Logs Incrementais em Arquivos de Texto

**Decisão**: Salvar logs em arquivos de texto incrementais

**Justificativa**:

- Histórico completo de execuções
- Facilita debugging e análise
- Não requer banco de dados
- Formato legível por humanos

**Alternativas consideradas**: Banco de dados, Logs binários, Apenas console

## 12.9. Tratamento de Erros por Fase

**Decisão**: Interromper pipeline na primeira fase com erro

**Justificativa**:

- Evita propagação de erros
- Mensagens de erro mais precisas
- Economiza recursos computacionais
- Facilita correção pelo usuário

**Alternativas consideradas**: Coletar todos os erros, Continuar apesar de erros

## 12.10. Suporte a Escopos Aninhados

**Decisão**: Implementar escopos léxicos com pilha de escopos

**Justificativa**:

- Comportamento intuitivo e esperado
- Permite sombreamento de variáveis
- Facilita implementação de blocos
- Alinhado com linguagens modernas

**Alternativas consideradas**: Escopo único global, Escopos dinâmicos

---

# 13. Limitações Atuais

Esta seção documenta as limitações conhecidas do compilador Physio Lang na versão atual.

## 13.1. Limitações do Analisador Léxico

- **Comentários de bloco não suportados**: Apenas comentários de linha (`//`) são suportados
- **Strings multilinha não suportadas**: Strings devem estar em uma única linha
- **Caracteres Unicode limitados**: Suporte básico a caracteres especiais em strings

## 13.2. Limitações do Analisador Sintático

- **Recursão à esquerda**: Gramática não suporta recursão à esquerda direta
- **Precedência fixa**: Precedência de operadores é fixa e não pode ser alterada dinamicamente
- **Delimitadores obrigatórios**: Blocos sempre requerem chaves `{}`, mesmo para instruções únicas

## 13.3. Limitações do Analisador Semântico

- **Divisão por zero**: Detecta apenas divisão por zero literal, não por variável
- **Análise de fluxo limitada**: Não detecta todos os casos de variáveis não inicializadas em fluxos complexos
- **Tipos genéricos**: Não suporta tipos genéricos ou templates
- **Inferência de tipos limitada**: Inferência funciona apenas em atribuições diretas

## 13.4. Limitações do Gerador de Código

- **Otimizações básicas**: Não realiza otimizações avançadas de código
- **Variáveis temporárias**: Gera muitas variáveis temporárias que poderiam ser otimizadas
- **Dead code elimination**: Não remove código inacessível
- **Minificação**: Não minifica código JavaScript gerado

## 13.5. Limitações da Linguagem

- **Sem funções definidas pelo usuário**: Não é possível definir funções personalizadas
- **Sem classes ou objetos**: Não suporta programação orientada a objetos
- **Sem módulos**: Não há sistema de módulos ou imports
- **Sem tratamento de exceções**: Não há try/catch ou tratamento de erros em runtime
- **Sem ponteiros ou referências**: Apenas passagem por valor

## 13.6. Limitações de Performance

- **Análise sequencial**: Não utiliza paralelismo para análise de grandes arquivos
- **Sem cache**: Não mantém cache de análises anteriores
- **Regeneração completa**: Sempre regenera código JavaScript completo, mesmo para mudanças pequenas

## 13.7. Limitações de Integração

- **API síncrona**: Operações de compilação são síncronas e podem bloquear
- **Sem streaming**: Não suporta compilação incremental ou streaming
- **Limite de tamanho**: Arquivos muito grandes podem causar problemas de memória

## 13.8. Limitações de Testes

- **Cobertura incompleta**: Nem todos os casos extremos são testados
- **Testes manuais**: Alguns testes ainda são executados manualmente
- **Sem testes de performance**: Não há benchmarks de performance

## 13.9. Limitações de Documentação

- **Documentação parcial**: Algumas funcionalidades avançadas não estão completamente documentadas
- **Exemplos limitados**: Poucos exemplos de casos de uso complexos
- **Sem tutoriais**: Não há tutoriais passo a passo para iniciantes

## 13.10. Roadmap de Melhorias

Limitações planejadas para serem resolvidas em versões futuras:

- [ ] Suporte a funções definidas pelo usuário
- [ ] Comentários de bloco (`/* */`)
- [ ] Análise de fluxo mais robusta
- [ ] Otimizações de código gerado
- [ ] Sistema de módulos
- [ ] Tratamento de exceções
- [ ] Compilação incremental
- [ ] Testes automatizados mais abrangentes

---

# 14. Vídeo Demonstrativo

A seguir está o link para o vídeo demonstrativo do analisador semântico e do gerador de código sendo executados junto com uma explicação das principais funcionalidades implementadas:

[Link para o vídeo demonstrativo](https://drive.google.com/drive/folders/1OCDsbpPKHrVP0tP7uHMUVyARW314W9Uk?usp=sharing)
