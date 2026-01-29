# Documentação da Linguagem **Physio Lang** – Versão 3

_(Physiotherapy Programming Language)_

## Sumário

1. [Nome, Logotipo e Extensão](#nome-logotipo-e-extensão)
   - 1.1. [Filosofia de Design](#11-filosofia-de-design)
2. [Tipos de Dados](#tipos-de-dados)
3. [Tabela de Tokens](#tabela-de-tokens)
4. [Gramática Formal](#gramática-formal)
5. [Funções Nativas](#5-funções-nativas)
   - 5.1. [Entrada e Saída](#51-entrada-e-saída)
   - 5.2. [Manipulação de Listas](#52-manipulação-de-listas)
   - 5.3. [Hardware e Sensores](#53-hardware-e-sensores)
   - 5.4. [Utilitários](#54-utilitários)
6. [Demais Definições da Linguagem](#demais-definições-da-linguagem)
   - 6.1. [Tipagem](#tipagem)
   - 6.2. [Declaração de Variáveis](#declaração-de-variáveis)
   - 6.3. [Abertura e Fechamento de Blocos](#abertura-e-fechamento-de-blocos)
   - 6.4. [Abertura e Fechamento de Strings](#abertura-e-fechamento-de-strings)
   - 6.5. [Estruturas de Controle](#estruturas-de-controle)
   - 6.6. [Operadores](#operadores)
   - 6.7. [Precedência dos Operadores](#precedência-dos-operadores)
   - 6.8. [Comentários](#comentários)
7. [**Regras Semânticas**](#regras-semânticas)
   - 7.1. [Declaração e Redeclaração de Variáveis](#declaração-e-redeclaração-de-variáveis)
   - 7.2. [Uso de Variáveis Não Inicializadas](#uso-de-variáveis-não-inicializadas)
   - 7.3. [Verificação de Tipos](#verificação-de-tipos)
   - 7.4. [Divisão por Zero](#divisão-por-zero)
   - 7.5. [Escopo de Variáveis](#escopo-de-variáveis)
   - 7.6. [Compatibilidade de Operadores](#compatibilidade-de-operadores)
   - 7.7. [Tabela de Símbolos](#tabela-de-símbolos)
8. [Regras de Erro](#regras-de-erro)
   - 8.1. [Erros Léxicos](#81-erros-léxicos)
   - 8.2. [Erros Sintáticos](#82-erros-sintáticos)
   - 8.3. [Erros Semânticos](#83-erros-semânticos)
9. [Geração de Código](#9-geração-de-código)
   - 9.1. [Máquina-Alvo: JavaScript](#91-máquina-alvo-javascript)
   - 9.2. [Processo de Transpilação](#92-processo-de-transpilação)
   - 9.3. [Código de Três Endereços (TAC)](#93-código-de-três-endereços-tac)
   - 9.4. [Exemplos de Mapeamento](#94-exemplos-de-mapeamento)
10. [Uso da Linguagem com Assistente IA](#10-uso-da-linguagem-com-assistente-ia)
11. [Exemplos e Testes da Linguagem](#11-exemplos-e-testes-da-linguagem)

---

## Nome, Logotipo e Extensão

**Nome da linguagem:** **Physio Lang**  
**Significado:** _Physiotherapy Language_ — uma linguagem de programação criada para permitir que terapeutas ocupacionais e fisioterapeutas criem rotinas de exercícios, avaliações e registros clínicos de forma estruturada e automatizada.

**Propósito:**  
A **Physio Lang** é uma linguagem de domínio específico (DSL) voltada para a **reabilitação motora de membros superiores**, com foco em atividades relacionadas à **preensão manual**. Sua sintaxe é semelhante ao Python, mas simplificada e adaptada ao português, permitindo que profissionais da saúde possam compreender e escrever código com facilidade.

**Extensão de arquivos:** `.phy`  
**Logotipo:**

<p align="center">
  <img src="../assets/logo/physio-lang-logo.png" alt="Physio Lang Logo" width="400">
</p>

### 1.1. Filosofia de Design

A **Physio Lang** foi projetada com base em três pilares fundamentais que guiam todas as decisões de design da linguagem:

#### **1. Acessibilidade para Profissionais de Saúde**

A linguagem prioriza a **clareza** e **intuitividade** sobre a complexidade técnica. Terapeutas ocupacionais e fisioterapeutas são o público-alvo principal, não programadores profissionais.

**Decisões de design baseadas neste pilar:**

- **Palavras-chave em português**: Todos os tokens, tipos de dados e estruturas de controle utilizam termos em português (`se`, `senao`, `para`, `enquanto`, `numero`, `texto`, `logico`).
- **Sintaxe similar ao Python**: A estrutura sintática é inspirada no Python por sua legibilidade, mas com adaptações para simplificar ainda mais (ex: ausência de `:` após condições).
- **Tipagem dinâmica**: Não requer declaração explícita de tipos, permitindo que iniciantes se concentrem na lógica do programa sem se preocupar com anotações de tipo.
- **Erros informativos**: Mensagens de erro em português, com indicação clara da linha e descrição do problema.

#### **2. Domínio Específico: Reabilitação Motora**

A linguagem não é de propósito geral — foi criada especificamente para o **contexto terapêutico**, com foco em **exercícios de reabilitação de membros superiores** e **preensão manual**.

**Decisões de design baseadas neste pilar:**

- **Funções nativas especializadas**: Funções como `ler_sensor()`, `iniciar_rotina()`, `registrar_dado()` e `gerar_relatorio()` são específicas do domínio de fisioterapia.
- **Integração com hardware de sensores**: Suporte nativo para leitura de dispositivos terapêuticos (luvas sensoriais, copos inteligentes, botões de força).
- **Estruturas de dados voltadas para o domínio**: Listas para armazenar séries de medições, textos para nomes de pacientes e atividades, números para valores de sensores.
- **Ausência de recursos desnecessários**: Não há suporte para ponteiros, classes, ou conceitos avançados de programação que não sejam necessários no contexto terapêutico.

#### **3. Simplicidade e Consistência**

A linguagem segue o princípio de **menor surpresa**: comportamentos previsíveis, sintaxe consistente e regras semânticas claras.

**Decisões de design baseadas neste pilar:**

- **Blocos delimitados por chaves `{}`**: Utiliza `{` e `}` para delimitar blocos, tornando o início e fim de estruturas visualmente explícitos.
- **Operadores familiares**: `+`, `-`, `*`, `/`, `==`, `!=`, `>`, `<`, `>=`, `<=`, `e`, `ou`, `nao` são operadores conhecidos de outras linguagens.
- **Acesso a listas com colchetes `[]`**: Padrão universal em linguagens de programação, facilitando a transferência de conhecimento.
- **Comentários com `//`**: Sintaxe amplamente reconhecida para comentários de linha única.
- **Funções com sintaxe clara**: `nome_funcao(parametros)` sem necessidade de declaração de tipo de retorno.

#### **Comparação de Sintaxe com Python**

| Característica              | Python                       | Physio Lang                          | Justificativa                             |
| --------------------------- | ---------------------------- | ------------------------------------ | ----------------------------------------- |
| **Palavras-chave**          | `if`, `else`, `for`, `while` | `se`, `senao`, `para`, `enquanto`    | Acessibilidade para falantes de português |
| **Delimitação de blocos**   | Indentação obrigatória       | Chaves `{}`                          | Maior clareza visual para iniciantes      |
| **Declaração de variáveis** | `x = 10`                     | `x = 10` ou `numero x = 10`          | Flexibilidade: dinâmica ou explícita      |
| **Tipos de dados**          | `int`, `str`, `bool`, `list` | `numero`, `texto`, `logico`, `lista` | Terminologia em português                 |
| **Comentários**             | `#`                          | `//`                                 | Padrão amplamente reconhecido             |
| **Estrutura de loop**       | `for i in range(1, 10):`     | `para i de 1 ate 10 {}`              | Sintaxe mais natural para contadores      |

#### **Por que JavaScript como Alvo de Compilação?**

A escolha do **JavaScript** como linguagem-alvo foi estratégica:

1. **Portabilidade**: JavaScript roda em navegadores (ambiente web) e servidores (Node.js), permitindo que programas Physio Lang sejam executados em qualquer plataforma.
2. **Integração com IDE web**: A IDE RehabSense é baseada em web, e JavaScript permite execução direta no navegador.
3. **Ecossistema maduro**: Facilita integrações futuras com bibliotecas de visualização de dados, APIs de hardware, e frameworks web.
4. **Familiaridade**: Caso terapeutas queiram visualizar o código gerado, JavaScript é mais comum que assembly ou bytecode.

---

## Tipos de Dados

A Physio Lang trabalha com quatro tipos básicos de dados, definidos dinamicamente durante a execução do código.

| Tipo em Physio Lang | Tipo técnico      | Descrição                                                                                                                                                              | Exemplo              |
| ------------------- | ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
| **numero**          | Inteiro / Decimal | Representa valores numéricos, usados para cálculos, repetições ou medições.                                                                                            | `idade = 30`         |
| **texto**           | String            | Cadeia de caracteres usada para armazenar palavras, nomes e mensagens.                                                                                                 | `nome = "Paulo"`     |
| **logico**          | Booleano          | Valor binário que pode ser `verdadeiro` ou `falso`.                                                                                                                    | `ativo = verdadeiro` |
| **lista**           | Vetor             | Estrutura que armazena múltiplos valores em sequência. Suporta acesso por índice usando colchetes (ex: `lista[0]`) e funções nativas como `adicionar()` e `remover()`. | `notas = []`         |

**Operações com Listas:**

- Acesso por índice: `lista[índice]`
- Adição de elementos: `adicionar(lista, valor)`
- Remoção de elementos: `remover(lista, posicao)`
- Contagem de elementos: `tamanho(lista)`

---

## Tabela de Tokens

### Tipos de Dados

| Lexema   | Token Correspondente |
| -------- | -------------------- |
| `numero` | TIPO_NUMERO          |
| `texto`  | TIPO_TEXTO           |
| `logico` | TIPO_LOGICO          |
| `lista`  | TIPO_LISTA           |

### Valores Literais

| Lexema       | Token Correspondente |
| ------------ | -------------------- |
| `verdadeiro` | VALOR_VERDADEIRO     |
| `falso`      | VALOR_FALSO          |
| `123`        | NUMERO               |
| `"texto"`    | TEXTO                |

### Palavras Reservadas de Controle

| Lexema     | Token Correspondente |
| ---------- | -------------------- |
| `se`       | PALAVRA_SE           |
| `senao`    | PALAVRA_SENAO        |
| `para`     | PALAVRA_PARA         |
| `enquanto` | PALAVRA_ENQUANTO     |
| `de`       | PALAVRA_DE           |
| `ate`      | PALAVRA_ATE          |

### Procedimentos (sem retorno)

| Lexema            | Token Correspondente         |
| ----------------- | ---------------------------- |
| `mostrar`         | PROCEDIMENTO_MOSTRAR         |
| `adicionar`       | PROCEDIMENTO_ADICIONAR       |
| `remover`         | PROCEDIMENTO_REMOVER         |
| `esperar`         | PROCEDIMENTO_ESPERAR         |
| `iniciar_rotina`  | PROCEDIMENTO_INICIAR_ROTINA  |
| `registrar_dado`  | PROCEDIMENTO_REGISTRAR_DADO  |
| `gerar_relatorio` | PROCEDIMENTO_GERAR_RELATORIO |

### Funções (com retorno)

| Lexema       | Token Correspondente |
| ------------ | -------------------- |
| `ler`        | FUNCAO_LER           |
| `tamanho`    | FUNCAO_TAMANHO       |
| `ler_sensor` | FUNCAO_LER_SENSOR    |

### Delimitadores

| Lexema | Token Correspondente         |
| ------ | ---------------------------- |
| `{`    | DELIMITADOR_ABRE_BLOCO       |
| `}`    | DELIMITADOR_FECHA_BLOCO      |
| `(`    | DELIMITADOR_ABRE_PARENTESES  |
| `)`    | DELIMITADOR_FECHA_PARENTESES |
| `[`    | DELIMITADOR_ABRE_COLCHETE    |
| `]`    | DELIMITADOR_FECHA_COLCHETE   |
| `,`    | DELIMITADOR_VIRGULA          |
| `//`   | DELIMITADOR_COMENTARIO       |

### Operadores

| Lexema | Token Correspondente |
| ------ | -------------------- |
| `=`    | OPERADOR_ATRIBUICAO  |
| `+`    | OPERADOR_ARITMETICO  |
| `-`    | OPERADOR_ARITMETICO  |
| `*`    | OPERADOR_ARITMETICO  |
| `/`    | OPERADOR_ARITMETICO  |
| `%`    | OPERADOR_ARITMETICO  |
| `==`   | OPERADOR_RELACIONAL  |
| `!=`   | OPERADOR_RELACIONAL  |
| `>`    | OPERADOR_RELACIONAL  |
| `<`    | OPERADOR_RELACIONAL  |
| `>=`   | OPERADOR_RELACIONAL  |
| `<=`   | OPERADOR_RELACIONAL  |
| `e`    | OPERADOR_E           |
| `ou`   | OPERADOR_OU          |
| `nao`  | OPERADOR_NAO         |

### Identificadores

| Lexema     | Token Correspondente |
| ---------- | -------------------- |
| `variavel` | IDENTIFICADOR        |
| `paciente` | IDENTIFICADOR        |
| `contador` | IDENTIFICADOR        |

---

## Gramática Formal

A gramática da Physio Lang é definida por regras de produção que especificam a estrutura sintática válida da linguagem.

### Símbolos Terminais

Símbolos terminais são os tokens gerados pelo analisador léxico:

```
TIPOS: TIPO_NUMERO, TIPO_TEXTO, TIPO_LOGICO, TIPO_LISTA
VALORES: NUMERO, TEXTO, VALOR_VERDADEIRO, VALOR_FALSO, IDENTIFICADOR
CONTROLE: PALAVRA_SE, PALAVRA_SENAO, PALAVRA_PARA, PALAVRA_ENQUANTO, PALAVRA_DE, PALAVRA_ATE
PROCEDIMENTOS: PROCEDIMENTO_MOSTRAR, PROCEDIMENTO_ADICIONAR, PROCEDIMENTO_REMOVER,
               PROCEDIMENTO_ESPERAR, PROCEDIMENTO_INICIAR_ROTINA,
               PROCEDIMENTO_REGISTRAR_DADO, PROCEDIMENTO_GERAR_RELATORIO
FUNCOES: FUNCAO_LER, FUNCAO_TAMANHO, FUNCAO_LER_SENSOR
DELIMITADORES: DELIMITADOR_ABRE_BLOCO, DELIMITADOR_FECHA_BLOCO,
               DELIMITADOR_ABRE_PARENTESES, DELIMITADOR_FECHA_PARENTESES,
               DELIMITADOR_ABRE_COLCHETE, DELIMITADOR_FECHA_COLCHETE, DELIMITADOR_VIRGULA
OPERADORES: OPERADOR_ATRIBUICAO, OPERADOR_ARITMETICO, OPERADOR_RELACIONAL,
            OPERADOR_E, OPERADOR_OU, OPERADOR_NAO
```

### Símbolos Não-Terminais

```
<programa>              → sequência principal de instruções
<instrucao>             → declaração, atribuição ou estrutura de controle
<declaracao>            → declaração de variável com ou sem tipo
<declaracao_tipada>     → declaração com tipo explícito
<atribuicao>            → atribuição de valor a variável
<estrutura_se>          → condicional if/else
<estrutura_para>        → laço for
<estrutura_enquanto>    → laço while
<bloco>                 → conjunto de instruções entre chaves
<chamada_funcao>        → invocação de função ou procedimento
<expressao>             → expressão lógica, relacional ou aritmética
<ou>                    → disjunção lógica
<e>                     → conjunção lógica
<relacional>            → comparação relacional
<aditivo>               → adição e subtração
<multiplicativo>        → multiplicação, divisão e módulo
<unario>                → negação lógica e aritmética
<primario>              → literal, identificador ou expressão entre parênteses
<acesso_lista>          → acesso a elemento de lista por índice
<argumentos>            → lista de argumentos de função
```

### Regras de Produção

#### Estrutura Principal

```
<programa> → <instrucao>*

<instrucao> → <declaracao_tipada>
            | <declaracao>
            | <atribuicao>
            | <estrutura_se>
            | <estrutura_para>
            | <estrutura_enquanto>
            | <chamada_funcao>
```

#### Declarações e Atribuições

```
<declaracao_tipada> → (TIPO_NUMERO | TIPO_TEXTO | TIPO_LOGICO | TIPO_LISTA)
                      IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>

<declaracao> → IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>

<atribuicao> → IDENTIFICADOR OPERADOR_ATRIBUICAO <expressao>
             | IDENTIFICADOR DELIMITADOR_ABRE_COLCHETE <expressao> DELIMITADOR_FECHA_COLCHETE OPERADOR_ATRIBUICAO <expressao>
```

#### Estruturas de Controle

```
<estrutura_se> → PALAVRA_SE <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO
                 [PALAVRA_SENAO DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO]

<estrutura_para> → PALAVRA_PARA IDENTIFICADOR PALAVRA_DE <expressao>
                   PALAVRA_ATE <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO

<estrutura_enquanto> → PALAVRA_ENQUANTO <expressao> DELIMITADOR_ABRE_BLOCO <bloco> DELIMITADOR_FECHA_BLOCO

<bloco> → <instrucao>*
```

#### Chamadas de Função

```
<chamada_funcao> → (PROCEDIMENTO_* | FUNCAO_* | IDENTIFICADOR)
                   DELIMITADOR_ABRE_PARENTESES <argumentos>? DELIMITADOR_FECHA_PARENTESES

<argumentos> → <expressao> (DELIMITADOR_VIRGULA <expressao>)*
```

#### Expressões (com precedência de operadores)

```
<expressao> → <ou>

<ou> → <e> (OPERADOR_OU <e>)*

<e> → <relacional> (OPERADOR_E <relacional>)*

<relacional> → <aditivo> (OPERADOR_RELACIONAL <aditivo>)*

<aditivo> → <multiplicativo> (OPERADOR_ARITMETICO <multiplicativo>)*

<multiplicativo> → <unario> (OPERADOR_ARITMETICO <unario>)*

<unario> → OPERADOR_NAO <unario>
         | OPERADOR_SUBTRACAO <unario>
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
```

---

## 5. Funções Nativas

O compilador Physio Lang (via gerador de código para JavaScript) disponibiliza um conjunto de funções embutidas (runtime) para manipulação de dados, interação com o usuário e simulação de hardware.

### 5.1. Entrada e Saída

#### **mostrar**

- **Assinatura:** `mostrar(texto mensagem)`
- **Descrição:** Exibe uma mensagem ou valor no console de saída.
- **Implementação JS:** Mapeado diretamente para `console.log(msg)`.

#### **ler**

- **Assinatura:** `ler(texto mensagem)`
- **Retorno:** `texto`
- **Descrição:**

  - Exibe uma mensagem de solicitação e aguarda uma entrada de dados do usuário.
  - Em ambiente real, interage com a interface de entrada.
  - Em ambiente de teste/console, pode retornar um valor simulado.

- **Implementação JS:** Implementada como uma função assíncrona (`async`).

### 5.2. Manipulação de Listas

#### **adicionar**

- **Assinatura:** `adicionar(lista l, valor item)`
- **Descrição:** Adiciona um novo valor ao final da lista fornecida.
- **Implementação JS:** Utiliza `Array.push(item)`.

#### **remover**

- **Assinatura:** `remover(lista l, posicao item)`
- **Retorno:** _(tipo variável)_ — o valor removido.
- **Descrição:**

  - Remove e retorna o último elemento da lista.
  - Atua como operação de pilha (`pop`); não aceita índices específicos.

- **Implementação JS:** Utiliza `Array.pop()`.

#### **tamanho**

- **Assinatura:** `tamanho(objeto o)`
- **Retorno:** `numero`
- **Descrição:**

  - Retorna a quantidade de elementos se o objeto for uma lista.
  - Retorna o número de caracteres se for um texto.

- **Implementação JS:** Acessa a propriedade `.length`.

### 5.3. Hardware e Sensores

#### **ler_sensor**

- **Assinatura:** `ler_sensor(texto tipo_sensor)`
- **Retorno:** `numero`
- **Descrição:**
  Realiza a leitura de um valor numérico proveniente de um sensor de hardware (como dinamômetro ou sensor de pressão). O parâmetro `tipo_sensor` especifica qual sensor deve ser lido (ex: "pressao", "forca", "angulo").
- **Implementação JS:** Comportamento híbrido:

  - **Modo Hardware:** Tenta acessar `window.RehabHardware.readGrip()` (integração com IDE).
  - **Modo Simulação:** Se não houver hardware, gera um valor aleatório entre 0 e 100 e exibe um log:
    `"[SENSOR] Leitura: ..."`.

### 5.4. Utilitários

#### **esperar**

- **Assinatura:** `esperar(numero segundos)`
- **Descrição:**
  Pausa a execução do programa por uma quantidade determinada de segundos — útil para criar intervalos entre exercícios.
- **Implementação JS:**
  Implementada com laço de **espera ativa (busy wait)**, comparando `Date.now()` com o tempo inicial.

## 6. Demais Definições da Linguagem

### 6.1. Tipagem

- A Physio Lang utiliza **tipagem dinâmica**. O tipo de uma variável é inferido automaticamente no momento da atribuição.
- Isso significa que o programador não precisa declarar o tipo antes de atribuir um valor.
- Entretanto, é possível declarar o tipo explicitamente para maior clareza e verificação semântica.

**Exemplos:**

```phy
// Tipagem dinâmica
idade = 30
nome = "Ana"
ativo = verdadeiro

// Tipagem explícita (recomendada)
numero peso = 75.5
texto endereco = "Rua ABC"
logico aprovado = verdadeiro
lista notas = []
```

### 6.2. Declaração de Variáveis

- Variáveis podem ser criadas de duas formas:
  1. **Declaração implícita**: `identificador = valor`
  2. **Declaração explícita**: `tipo identificador = valor`

```phy
// Implícita
paciente = "Carlos"

// Explícita
numero forca_inicial = 42
```

#### 6.2.1. Valores Padrão de Inicialização

Quando uma variável é declarada com tipo explícito mas sem valor inicial, ela é automaticamente inicializada com um valor padrão conforme seu tipo:

| Tipo     | Valor Padrão | Descrição                                   |
| -------- | ------------ | ------------------------------------------- |
| `numero` | `0`          | Zero para valores numéricos                 |
| `texto`  | `""`         | String vazia para textos                    |
| `logico` | `null`       | Nulo para valores lógicos não inicializados |
| `lista`  | `null`       | Nulo para listas não inicializadas          |

**Exemplos:**

```phy
// Declarações com inicialização explícita
numero idade = 30           // idade vale 30
texto nome = "Ana"          // nome vale "Ana"

// Declarações sem inicialização (valores padrão aplicados)
numero contador             // contador vale 0
texto mensagem              // mensagem vale ""
logico ativo                // ativo vale null
lista dados                 // dados vale null
```

**Importante:** A linguagem realiza tipagem dinâmica, então declarações sem tipo explícito devem sempre incluir um valor inicial para que o tipo possa ser inferido.

---

### 6.3. Abertura e Fechamento de Blocos

- Blocos são definidos com `{` e `}`.
- O uso de indentação não é obrigatório, mas recomendado para legibilidade.

```phy
se idade > 60 {
    mostrar("Paciente idoso")
}
```

---

### 6.4. Abertura e Fechamento de Strings

- Strings são delimitadas por aspas duplas (`"`).
- Caracteres especiais e espaços são permitidos.

```phy
mensagem = "Iniciar exercício de preensão palmar."
```

---

### 6.5. Estruturas de Controle

#### **Condicional (se / senao)**

Permite executar um bloco de instruções de acordo com uma condição lógica.

```phy
se condição {
    instruções
}
senao {
    instruções_alternativas
}
```

**Exemplo:**

```phy
se forca < 50 {
    mostrar("Força insuficiente")
}
senao {
    mostrar("Força adequada")
}
```

---

#### **Laço de Repetição (para)**

Permite executar um conjunto de instruções um número determinado de vezes.

```phy
para variável de início ate fim {
    instruções
}
```

**Exemplo:**

```phy
para i de 0 ate 3 {
    mostrar("Repetição " + i)
}
```

---

#### **Laço Condicional (enquanto)**

Repete um bloco enquanto a condição for verdadeira.

```phy
enquanto condição {
    instruções
}
```

**Exemplo:**

```phy
contador = 0
enquanto contador < 5 {
    mostrar("Execução número " + contador)
    contador = contador + 1
}
```

---

### 6.6. Operadores

| Categoria       | Operadores                       | Exemplo            |
| --------------- | -------------------------------- | ------------------ |
| **Aritméticos** | `+`, `-`, `*`, `/`, `%`          | `a + b`, `a % 2`   |
| **Relacionais** | `>`, `<`, `>=`, `<=`, `==`, `!=` | `idade >= 18`      |
| **Lógicos**     | `e`, `ou`, `nao`                 | `a e b`, `nao a`   |
| **Atribuição**  | `=`                              | `variavel = valor` |

---

### 6.7. Precedência dos Operadores

| Prioridade | Categoria                | Operadores                       |
| ---------- | ------------------------ | -------------------------------- |
| 1          | Parênteses               | `( )`                            |
| 2          | Negação lógica e unários | `nao`, `-` (unário)              |
| 3          | Multiplicação e divisão  | `*`, `/`, `%`                    |
| 4          | Soma e subtração         | `+`, `-`                         |
| 5          | Relacionais              | `>`, `<`, `>=`, `<=`, `==`, `!=` |
| 6          | Lógicos                  | `e`, `ou`                        |
| 7          | Atribuição               | `=`                              |

---

### 6.8. Comentários

- A Physio Lang suporta apenas **comentários de linha**.
- Linhas iniciadas com `//` são ignoradas pelo interpretador.
- Comentários de bloco não são suportados.

```phy
// Este é um comentário de exemplo
mostrar("Iniciando rotina")
```

---

## Regras Semânticas

Esta seção define as regras semânticas da linguagem Physio Lang, implementadas pelo analisador semântico durante a fase de compilação.

### 7.1. Declaração e Redeclaração de Variáveis

#### **Regra:**

- Em **tipagem dinâmica** (sem especificar tipo), a primeira atribuição **declara e inicializa** a variável automaticamente.
- Em **tipagem explícita** (com tipo especificado), a variável deve ser declarada antes de atribuições subsequentes.
- Uma variável **não pode ser redeclarada** no mesmo escopo (apenas se tipo explícito for usado duas vezes).
- Variáveis declaradas em escopos aninhados (como dentro de blocos `se`, `para`, `enquanto`) são locais a esse escopo.

#### **Exemplos válidos:**

```phy
// Tipagem dinâmica - primeira atribuição declara automaticamente
x = 10
nome = "Ana"

// Tipagem explícita
numero peso = 75.5
texto endereco = "Rua ABC"

se x > 5 {
    y = 20  // y é declarada e local ao bloco 'se'
    mostrar(y)
}
```

#### **Exemplos inválidos:**

```phy
// Redeclaração com tipo explícito
numero x = 10
numero x = 20  // ERRO: Variável 'x' já foi declarada na linha 1

// Usar variável antes de qualquer atribuição (fora do alcance)
mostrar(z)  // ERRO: Variável 'z' não foi declarada
```

#### **Observação importante:**

Na tipagem dinâmica, estas duas formas são válidas e equivalentes:

```phy
x = 10        // Declara x dinamicamente
x = 20        // Reatribui valor a x (não é redeclaração)
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: variável 'x' já foi declarada na linha M (apenas para tipos explícitos)
[Linha N] Erro semântico: variável 'z' não foi declarada
```

---

### 7.2. Uso de Variáveis Não Inicializadas

#### **Regra:**

- Toda variável deve ser **inicializada antes de ser usada** em expressões.
- Uma variável é considerada inicializada quando recebe um valor através de:
  - Declaração com atribuição: `numero x = 10`
  - Atribuição posterior: `x = 20`

#### **Exemplos válidos:**

```phy
numero x = 10
numero y = x + 5  // x está inicializada

numero z
z = 15
mostrar(z)  // z foi inicializada na linha anterior
```

#### **Exemplos inválidos:**

```phy
numero x
numero y = x + 5  // ERRO: 'x' pode não estar inicializada

numero a
mostrar(a)  // ERRO: 'a' pode não estar inicializada
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: variável 'x' pode não estar inicializada
```

---

### 7.3. Verificação de Tipos

#### **Regra:**

- Quando uma variável é declarada com **tipo explícito**, o tipo da expressão atribuída deve ser **compatível**.
- A Physio Lang possui **coerção automática** apenas em **operações de concatenação**: `texto + numero` resulta em `texto`.
- **Atribuições diretas** exigem tipos compatíveis - não há coerção automática.
- Operações devem ser realizadas entre tipos compatíveis, com conversão automática apenas em contextos específicos.

#### **Compatibilidade de tipos:**

| Operação                     | Tipos aceitos                | Resultado |
| ---------------------------- | ---------------------------- | --------- |
| Aritméticas (+, -, \*, /, %) | `numero` com `numero`        | `numero`  |
| Concatenação (+)             | `texto` com qualquer tipo    | `texto`   |
| Relacionais (>, <, >=, <=)   | `numero` com `numero`        | `logico`  |
| Igualdade (==)               | Qualquer tipo (mesmos tipos) | `logico`  |
| Lógicas (e, ou, nao)         | `logico` com `logico`        | `logico`  |

#### **Exemplos válidos:**

```phy
numero x = 10
numero y = x + 5  // Ambos são números

texto nome = "Ana"
texto sobrenome = "Silva"
texto completo = nome + sobrenome  // Concatenação de textos

// Coerção automática: APENAS em operações de concatenação
texto mensagem = "Idade: " + 25  // Resultado: "Idade: 25"
numero idade = 30
texto info = "Paciente tem " + idade + " anos"  // "Paciente tem 30 anos"

logico ativo = verdadeiro
logico inativo = nao ativo  // Negação lógica
```

#### **Exemplos inválidos:**

```phy
// ATRIBUIÇÃO DIRETA incompatível
numero x = "texto"  // ERRO: tipo incompatível em declaração explícita
texto a = 10        // ERRO: tipo incompatível - não há coerção em atribuição direta

// Operações aritméticas com tipos incompatíveis
numero a = 10
texto b = "20"
numero c = a + b  // ERRO: não pode somar número com texto diretamente
                  // (use concatenação se quiser texto: texto c = a + b funcionaria)

// Comparação relacional com tipos incompatíveis
logico resultado = 5 > "texto"  // ERRO: comparação relacional requer números
```

#### **Distinção importante - Coerção vs Atribuição:**

**✓ Coerção permitida em EXPRESSÕES de concatenação:**

```phy
texto resultado = "Valor: " + 100  // OK - concatenação com +
```

**✗ Coerção NÃO permitida em ATRIBUIÇÕES diretas:**

```phy
texto x = 100  // ERRO - atribuição direta incompatível
```

**Conversão explícita quando necessário:**

```phy
// Se precisar converter, use concatenação explícita
numero valor = 100
texto valor_texto = "" + valor  // Converte via concatenação
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: tipo incompatível: esperado 'numero', mas expressão retorna 'texto'
[Linha N] Erro semântico: tipo incompatível: esperado 'texto', mas expressão retorna 'numero'
[Linha N] Erro semântico: operador '>' requer operandos numéricos
```

### 7.4. Divisão por Zero

#### **Regra:**

- Divisões por zero são detectadas **em tempo de compilação** quando o divisor é um **literal inteiro zero**.
- Esta verificação previne erros evidentes antes da execução.

#### **Exemplos válidos:**

```phy
numero x = 10 / 2  // Divisão válida
numero y = 100 / (5 + 5)  // Expressão válida
```

#### **Exemplos inválidos:**

```phy
numero x = 10 / 0  // ERRO: Divisão por zero detectada

numero y = (5 + 3) / 0  // ERRO: Divisão por zero detectada
```

#### **Observação:**

- Divisões por variáveis cujo valor pode ser zero em tempo de execução **não são detectadas** pelo analisador semântico:

```phy
numero divisor = 0
numero resultado = 10 / divisor  // Não detectado em tempo de compilação
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: divisão por zero detectada
```

---

### 7.5. Escopo de Variáveis

#### **Regra:**

- A Physio Lang utiliza **escopo léxico** (estático) e **tipagem dinâmica**.
- Variáveis são criadas na primeira atribuição dentro de seu escopo.
- Variáveis declaradas dentro de blocos (`se`, `para`, `enquanto`) são **locais** a esse bloco.
- Variáveis declaradas fora de blocos pertencem ao **escopo global**.
- Variáveis em escopos internos podem **sombrear** variáveis de escopos externos (não é um erro).
- Com tipagem dinâmica, não é necessário declarar o tipo - a primeira atribuição cria a variável.

#### **Exemplos válidos:**

```phy
x = 10  // Escopo global, tipagem dinâmica

se x > 5 {
    y = 20  // Escopo local ao bloco 'se', criada na primeira atribuição
    mostrar(y)  // OK: y existe neste escopo
}

// mostrar(y)  // ERRO: y não existe fora do bloco

para i de 0 ate 3 {
    temp = i * 2  // Escopo local ao bloco 'para'
    mostrar(temp)
}

// Com tipagem explícita
numero idade = 25  // Escopo global
texto nome = "Carlos"  // Escopo global
```

#### **Sombreamento (shadowing) com tipagem dinâmica:**

```phy
x = 10  // Escopo global

se verdadeiro {
    x = 20  // Reatribui a variável global (mesma variável)
    mostrar(x)  // Exibe 20
}

mostrar(x)  // Exibe 20 (variável global foi alterada)
```

#### **Sombreamento com tipos diferentes:**

```phy
numero x = 10  // Escopo global, tipo explícito

se verdadeiro {
    texto x = "teste"  // Nova variável local com tipo diferente, sombreia a global
    mostrar(x)  // Exibe "teste"
}

mostrar(x)  // Exibe 10 (variável global número não foi alterada)
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: variável 'y' não foi declarada (fora do escopo)
```

---

### 7.6. Compatibilidade de Operadores

#### **Regra:**

- Cada operador possui **tipos de operandos aceitos**.
- A tentativa de usar operadores com tipos incompatíveis resulta em erro semântico.
- O operador `+` possui comportamento especial: concatena quando pelo menos um operando é `texto`.

#### **Tabela de compatibilidade:**

| Operador             | Operandos aceitos            | Tipo de retorno | Observação                     |
| -------------------- | ---------------------------- | --------------- | ------------------------------ |
| `+`                  | `numero`, `numero`           | `numero`        | Soma aritmética                |
| `+`                  | `texto`, qualquer tipo       | `texto`         | Concatenação com coerção       |
| `-`, `*`, `/`, `%`   | `numero`, `numero`           | `numero`        | Operações aritméticas          |
| `>`, `<`, `>=`, `<=` | `numero`, `numero`           | `logico`        | Apenas números são comparáveis |
| `==`, `!=`           | Qualquer tipo (ambos iguais) | `logico`        | Igualdade e desigualdade       |
| `e`, `ou`            | `logico`, `logico`           | `logico`        | Operações lógicas binárias     |
| `nao`                | `logico`                     | `logico`        | Negação lógica                 |

#### **Exemplos válidos:**

```phy
// Aritméticas
numero soma = 10 + 5           // 15
numero subtracao = 10 - 5      // 5
numero multiplicacao = 10 * 5  // 50
numero divisao = 10 / 5        // 2
numero modulo = 10 % 3         // 1

// Concatenação (coerção automática)
texto mensagem1 = "Idade: " + 25              // "Idade: 25"
texto mensagem2 = "Total: " + 100 + " reais"  // "Total: 100 reais"
texto info = "Valor " + 3.14                  // "Valor 3.14"

// Comparações relacionais (apenas números)
logico maior = 10 > 5          // verdadeiro
logico menor = 10 < 5          // falso
logico maior_igual = 10 >= 10  // verdadeiro

// Igualdade (qualquer tipo)
logico igual_num = 5 == 5           // verdadeiro
logico igual_texto = "a" == "b"     // falso
logico igual_logico = verdadeiro == verdadeiro  // verdadeiro

// Operações lógicas
logico condicao = verdadeiro e falso     // falso
logico outra = verdadeiro ou falso       // verdadeiro
logico negacao = nao verdadeiro          // falso
```

#### **Exemplos inválidos:**

```phy
// Tentar fazer aritmética com texto
numero x = "10" - 5  // ERRO: operador '-' requer operandos numéricos

// Tentar comparar texto com número
logico compara = "abc" > 5  // ERRO: operador '>' requer operandos numéricos

// Comparação relacional entre textos não é permitida
logico ordem = "abc" < "def"  // ERRO: operador '<' requer operandos numéricos

// Operações lógicas com não-booleanos
logico a = 5 e 10  // ERRO: operador 'e' requer operandos lógicos

// Negação de não-booleano
logico y = nao 10  // ERRO: operador 'nao' requer operando lógico
```

#### **Mensagem de erro:**

```
[Linha N] Erro semântico: operador '-' requer operandos numéricos, mas lado direito é 'texto'
[Linha N] Erro semântico: operador '>' requer operandos numéricos
[Linha N] Erro semântico: operador 'e' requer operandos lógicos, mas lado esquerdo é 'numero'
```

---

### 7.7. Tabela de Símbolos

#### **Descrição:**

- O analisador semântico gera uma **Tabela de Símbolos** contendo informações sobre todas as variáveis declaradas no programa.
- A tabela é salva no arquivo `testes/logs_execucao/tabela_simbolos.txt` após a análise.

#### **Informações armazenadas para cada símbolo:**

| Campo                   | Descrição                                                              |
| ----------------------- | ---------------------------------------------------------------------- |
| **Identificador**       | Nome da variável                                                       |
| **Tipo**                | Tipo da variável (`numero`, `texto`, `logico`, `lista`, ou `dinâmico`) |
| **Escopo**              | Escopo onde foi declarada (ex: `escopo_0` = global)                    |
| **Linha de declaração** | Número da linha onde foi declarada                                     |
| **Inicializada**        | Se a variável recebeu um valor (`Sim` ou `Não`)                        |
| **Usada**               | Se a variável foi referenciada no código (`Sim` ou `Não`)              |

#### **Rastreamento de Variáveis Não Utilizadas:**

O campo "Usada" na tabela de símbolos indica se uma variável declarada foi efetivamente referenciada durante a execução do programa. Variáveis marcadas como "Usada: Não" representam:

- **Variáveis declaradas mas nunca referenciadas** no restante do código
- **Potenciais problemas de lógica** onde uma variável foi criada mas esquecida
- **Oportunidades de otimização** para remoção de código morto

**Importante:** Atualmente este rastreamento serve para análise e registro interno na tabela de símbolos. O compilador **não emite avisos ou erros** para variáveis não utilizadas, mas esta informação está disponível para revisão manual do código.

**Exemplo:**

```phy
numero contador = 0      // Usada: Sim (referenciada na linha 3)
numero auxiliar = 5      // Usada: Não (declarada mas nunca usada)
mostrar(contador)        // Referencia 'contador'
```

Na tabela de símbolos, `contador` terá "Usada: Sim" e `auxiliar` terá "Usada: Não".

#### **Formato da tabela de símbolos:**

```
================================================================================
TABELA DE SÍMBOLOS
================================================================================

Identificador: x
  Tipo: numero
  Escopo: escopo_0
  Linha de declaração: 1
  Inicializada: Sim
  Usada: Sim

Identificador: nome
  Tipo: texto
  Escopo: escopo_0
  Linha de declaração: 2
  Inicializada: Sim
  Usada: Não

Identificador: temp
  Tipo: numero
  Escopo: escopo_1
  Linha de declaração: 5
  Inicializada: Sim
  Usada: Sim

================================================================================
```

#### **Exemplo de código e tabela gerada:**

**Código:**

```phy
numero x = 10
texto nome = "Carlos"

para i de 0 ate 3 {
    numero temp = i * 2
    mostrar(temp)
}
```

**Tabela de símbolos:**

```
Identificador: x
  Tipo: numero
  Escopo: escopo_0
  Linha de declaração: 1
  Inicializada: Sim
  Usada: Não

Identificador: nome
  Tipo: texto
  Escopo: escopo_0
  Linha de declaração: 2
  Inicializada: Sim
  Usada: Não

Identificador: i
  Tipo: numero
  Escopo: escopo_1
  Linha de declaração: 4
  Inicializada: Sim
  Usada: Sim

Identificador: temp
  Tipo: numero
  Escopo: escopo_1
  Linha de declaração: 5
  Inicializada: Sim
  Usada: Sim
```

---

### Resumo das Verificações Semânticas

O analisador semântico da Physio Lang realiza as seguintes verificações:

| #   | Verificação                       | Descrição                                                    |
| --- | --------------------------------- | ------------------------------------------------------------ |
| 1   | **Declaração e redeclaração**     | Verifica se variáveis foram declaradas e não redeclaradas    |
| 2   | **Inicialização**                 | Detecta uso de variáveis não inicializadas                   |
| 3   | **Compatibilidade de tipos**      | Verifica se tipos são compatíveis em atribuições e operações |
| 4   | **Divisão por zero**              | Detecta divisão por zero literal em tempo de compilação      |
| 5   | **Escopo de variáveis**           | Gerencia escopos e detecta acesso fora do escopo             |
| 6   | **Compatibilidade de operadores** | Verifica se operadores são aplicados a tipos corretos        |
| 7   | **Geração da tabela de símbolos** | Cria e salva tabela com informações sobre variáveis          |

---

## 8. Regras de Erro

Esta seção descreve os tipos de erros que podem ocorrer durante a compilação de programas Physio Lang e como eles são detectados e reportados pelo compilador.

### 8.1. Erros Léxicos

Erros léxicos ocorrem quando o analisador léxico encontra caracteres ou sequências de caracteres que não podem ser reconhecidos como tokens válidos da linguagem.

#### Tipos de Erros Léxicos:

**1. Caractere não reconhecido:**

- Ocorre quando um caractere não faz parte do alfabeto da linguagem
- Exemplo: uso de símbolos especiais não suportados (`@`, `#`, `$`, etc.)

**2. String não terminada:**

- Ocorre quando uma string é iniciada com `"` mas não é fechada antes do fim da linha ou arquivo
- Exemplo: `texto mensagem = "Esta string não foi fechada`

**3. Número malformado:**

- Ocorre quando um número não segue o formato esperado
- Exemplo: números com múltiplos pontos decimais (`123.45.67`)

#### Formato de Mensagem de Erro:

```
ERRO LÉXICO: Caractere não reconhecido '@' na linha 5
```

#### Exemplo de Código com Erro Léxico:

```phy
numero x = 10
texto nome = "João"  // ERRO: String não fechada
numero y = @valor    // ERRO: Caractere não reconhecido '@'
```

---

### 8.2. Erros Sintáticos

Erros sintáticos ocorrem quando a sequência de tokens não segue as regras gramaticais da linguagem Physio Lang.

#### Tipos de Erros Sintáticos:

**1. Token inesperado:**

- Ocorre quando um token aparece em um contexto onde não é esperado
- Exemplo: operador aritmético após um identificador sem operador de atribuição

**2. Token faltante:**

- Ocorre quando um token obrigatório está ausente
- Exemplos:
  - Falta de `{` após `se`, `enquanto` ou `para`
  - Falta de `}` para fechar um bloco
  - Falta de `)` para fechar uma expressão
  - Falta de operador entre condições em estruturas condicionais

**3. Estrutura malformada:**

- Ocorre quando estruturas de controle não seguem a sintaxe correta
- Exemplo: `para` sem `de` ou `ate`

#### Formato de Mensagem de Erro:

```
ERRO SINTÁTICO na linha N: Esperado TOKEN_X, encontrado TOKEN_Y
```

#### Exemplo de Código com Erro Sintático:

```phy
// ERRO: Falta operador 'e' entre as condições
se a < b  a < c {
    menor = a
}

// ERRO: Falta fechar bloco com }
senao {
    menor = b
// ERRO: Falta abrir bloco com {
```

#### Exemplo Completo de Erro Sintático:

```phy
// Programa com múltiplos erros sintáticos
numero a = 10
numero b = 20

// ERRO: Falta operador 'e' entre condições
se a < b  a < 5 {
    mostrar("Condição verdadeira")
 // ERRO: Falta fechar bloco
```

---

### 8.3. Erros Semânticos

Erros semânticos ocorrem quando o código está sintaticamente correto, mas viola regras semânticas da linguagem. Estes erros são detectados pelo analisador semântico após a análise sintática bem-sucedida.

#### Tipos de Erros Semânticos:

**1. Variável não declarada:**

- Ocorre quando uma variável é usada antes de ser declarada
- Mensagem: `variável 'x' não foi declarada`

**2. Variável redeclarada:**

- Ocorre quando uma variável é declarada novamente no mesmo escopo (apenas com tipo explícito)
- Mensagem: `variável 'x' já foi declarada na linha M`

**3. Variável não inicializada:**

- Ocorre quando uma variável é usada antes de receber um valor
- Mensagem: `variável 'x' pode não estar inicializada`

**4. Tipo incompatível:**

- Ocorre quando tipos incompatíveis são usados em operações ou atribuições
- Mensagem: `tipo incompatível: esperado 'numero', mas expressão retorna 'texto'`

**5. Divisão por zero:**

- Ocorre quando o divisor é literal zero (detectado em tempo de compilação)
- Mensagem: `divisão por zero detectada`

**6. Operador incompatível:**

- Ocorre quando operadores são aplicados a tipos incorretos
- Mensagem: `operador '>' requer operandos numéricos`

**7. Variável fora do escopo:**

- Ocorre quando uma variável é acessada fora de seu escopo de declaração
- Mensagem: `variável 'y' não foi declarada (fora do escopo)`

**8. Condição não-lógica:**

- Ocorre quando estruturas de controle recebem condições que não são do tipo `logico`
- Mensagem: `condição do 'se' deve ser lógica, mas é 'numero'`

#### Formato de Mensagem de Erro:

```
[Linha N] Erro semântico: descrição do erro
```

#### Exemplos de Código com Erros Semânticos:

```phy
// ERRO: Variável não declarada
mostrar(x)  // [Linha 1] Erro semântico: variável 'x' não foi declarada

// ERRO: Redeclaração
numero x = 10
numero x = 20  // [Linha 2] Erro semântico: variável 'x' já foi declarada na linha 1

// ERRO: Variável não inicializada
numero x
numero y = x + 5  // [Linha 2] Erro semântico: variável 'x' pode não estar inicializada

// ERRO: Tipo incompatível
numero x = "texto"  // [Linha 1] Erro semântico: tipo incompatível: esperado 'numero', mas expressão retorna 'texto'

// ERRO: Divisão por zero
numero resultado = 10 / 0  // [Linha 1] Erro semântico: divisão por zero detectada

// ERRO: Operador incompatível
logico resultado = "abc" > 5  // [Linha 1] Erro semântico: operador '>' requer operandos numéricos

// ERRO: Condição não-lógica
se 10 {  // [Linha 1] Erro semântico: condição do 'se' deve ser lógica, mas é 'numero'
    mostrar("Erro")
}
```

#### Tratamento de Erros Semânticos:

Quando um erro semântico é detectado:

1. O compilador interrompe a análise
2. Gera uma mensagem de erro detalhada com a linha exata
3. Registra o erro em `testes/logs_execucao/erros_semanticos.txt`
4. Não gera código JavaScript (a compilação falha)

---

## 9. Geração de Código

Esta seção descreve o processo de **transpilação** de código Physio Lang para **JavaScript**, a linguagem-alvo do compilador.

### 9.1. Máquina-Alvo: JavaScript

O compilador Physio Lang gera código **JavaScript (ECMAScript 2015+)** que pode ser executado em:

- **Navegadores modernos**: Chrome, Firefox, Safari, Edge
- **Node.js**: Execução em servidores ou ambientes locais
- **Ambientes embarcados**: Dispositivos IoT com suporte a JavaScript

**Características do código JavaScript gerado:**

- **Compatibilidade ES2015+**: Utiliza `let`, `const`, arrow functions, `async/await`
- **Funções nativas injetadas**: Runtime com implementações de `mostrar()`, `ler()`, `ler_sensor()`, etc.
- **Encapsulamento**: Código do usuário dentro de `async function main()`
- **Executável standalone**: Arquivo `.js` completo que pode ser executado sem dependências externas

### 9.2. Processo de Transpilação

O compilador executa as seguintes etapas para transformar código Physio Lang em JavaScript:

#### **Etapa 1: Análise Léxica**

- **Entrada**: Código-fonte `.phy`
- **Processo**: Tokenização do código em lexemas (palavras-chave, identificadores, operadores, literais)
- **Saída**: Lista de tokens com tipo, valor e posição no código

#### **Etapa 2: Análise Sintática**

- **Entrada**: Lista de tokens
- **Processo**: Construção da Árvore Sintática Abstrata (AST) seguindo a gramática da linguagem
- **Saída**: AST representando a estrutura hierárquica do programa

#### **Etapa 3: Análise Semântica**

- **Entrada**: AST
- **Processo**: Verificação de tipos, escopo de variáveis, uso correto de operadores, divisão por zero
- **Saída**: AST anotada com informações semânticas + Tabela de Símbolos

#### **Etapa 4: Geração de Código**

- **Entrada**: AST anotada
- **Processo**: Travessia da AST gerando código JavaScript equivalente
- **Saída**: Arquivo `.js` executável

**Diagrama do Pipeline:**

```
Código Physio Lang (.phy)
         |
         v
  [Analisador Léxico]
         |
         v
     Tokens
         |
         v
 [Analisador Sintático]
         |
         v
       AST
         |
         v
 [Analisador Semântico]
         |
         v
  AST + Tabela de Símbolos
         |
         v
  [Gerador de Código]
         |
         v
Código JavaScript (.js)
```

### 9.3. Código de Três Endereços (TAC)

O gerador de código implementa **Three-Address Code (TAC)**, uma representação intermediária onde cada instrução contém **no máximo um operador** e **até três endereços** (dois operandos e um destino).

**Propósito do TAC:**

- Simplificar expressões complexas em operações atômicas
- Facilitar otimizações futuras (eliminação de código morto, propagação de constantes)
- Garantir precedência correta de operadores
- Melhorar legibilidade do código gerado

**Exemplo de decomposição em TAC:**

**Código Physio Lang:**

```phy
mostrar("Tempo: " + t + "s")
```

**JavaScript gerado (TAC):**

```javascript
var _t1 = "Tempo: " + t; // Primeira concatenação
var _t2 = _t1 + "s"; // Segunda concatenação
mostrar(_t2); // Chamada de função
```

**Análise:**

1. Expressão original tem 2 operadores `+`
2. Decomposição em 2 operações de três endereços:
   - `_t1 = "Tempo: " + t`
   - `_t2 = _t1 + "s"`
3. Variáveis temporárias (`_t1`, `_t2`) armazenam resultados intermediários
4. Resultado final `_t2` é passado para a função `mostrar()`

### 9.4. Exemplos de Mapeamento

Esta seção demonstra como construções Physio Lang são mapeadas para JavaScript.

#### **Exemplo 1: Declaração de Variáveis**

**Physio Lang:**

```phy
nome = "Maria"
idade = 35
ativo = verdadeiro
notas = []
```

**JavaScript gerado:**

```javascript
let nome = "Maria";
let idade = 35;
let ativo = true;
let notas = [];
```

**Mapeamento:**

- Variáveis usam `let` (escopo de bloco)
- `verdadeiro` → `true`
- `falso` → `false`

---

#### **Exemplo 2: Estruturas de Controle**

**Physio Lang:**

```phy
se idade >= 18 {
    mostrar("Maior de idade")
} senao {
    mostrar("Menor de idade")
}
```

**JavaScript gerado:**

```javascript
if (idade >= 18) {
  mostrar("Maior de idade");
} else {
  mostrar("Menor de idade");
}
```

**Mapeamento:**

- `se` → `if`
- `senao` → `else`
- Chaves `{}` preservadas

---

#### **Exemplo 3: Loop `para`**

**Physio Lang:**

```phy
para i de 1 ate 5 {
    mostrar(i)
}
```

**JavaScript gerado:**

```javascript
for (let i = 1; i <= 5; i++) {
  mostrar(i);
}
```

**Mapeamento:**

- `para i de inicio ate fim` → `for (let i = inicio; i <= fim; i++)`
- Loop inclusivo: `ate` usa `<=` (não `<`)

---

#### **Exemplo 4: Funções Nativas**

**Physio Lang:**

```phy
mostrar("Iniciando...")
forca = ler_sensor("pressao")
adicionar(lista, forca)
tamanho_lista = tamanho(lista)
```

**JavaScript gerado:**

```javascript
mostrar("Iniciando...");
let forca = ler_sensor("pressao");
adicionar(lista, forca);
let tamanho_lista = tamanho(lista);
```

**Funções nativas implementadas no runtime:**

| Função Physio Lang        | Implementação JavaScript               |
| ------------------------- | -------------------------------------- |
| `mostrar(msg)`            | `console.log(msg)`                     |
| `ler()`                   | Função assíncrona simulando input      |
| `ler_sensor(tipo)`        | Leitura de hardware ou valor aleatório |
| `adicionar(lista, valor)` | `lista.push(valor)`                    |
| `remover(lista, pos)`     | `lista.splice(pos, 1)`                 |
| `tamanho(lista)`          | `lista.length`                         |
| `esperar(segundos)`       | Busy wait com `Date.now()`             |
| `iniciar_rotina()`        | Função customizada do domínio          |
| `registrar_dado()`        | Armazenamento em estrutura de dados    |
| `gerar_relatorio()`       | Geração de output formatado            |

---

#### **Exemplo 5: Operações com TAC**

**Physio Lang:**

```phy
resultado = (a + b) * (c - d)
```

**JavaScript gerado (TAC):**

```javascript
var _t1 = a + b; // Primeira operação
var _t2 = c - d; // Segunda operação
var _t3 = _t1 * _t2; // Terceira operação
let resultado = _t3; // Atribuição final
```

**Análise:**

- Expressão com 3 operadores (`+`, `-`, `*`) decomposta em 3 operações
- Precedência de parênteses respeitada pela ordem de decomposição
- Variáveis temporárias (`_t1`, `_t2`, `_t3`) garantem avaliação correta

---

#### **Exemplo 6: Programa Completo**

**Physio Lang:**

```phy
nome_atividade = "Teste de Força"
paciente = "João"

iniciar_rotina(nome_atividade, 30)

para i de 1 ate 3 {
    mostrar("Repetição " + i)
    forca = ler_sensor("pressao")
    registrar_dado("grip", forca)
    esperar(2)
}

gerar_relatorio(paciente)
```

**JavaScript gerado:**

```javascript
// [Runtime com funções nativas injetado aqui]

async function main() {
  let nome_atividade = "Teste de Força";
  let paciente = "João";

  iniciar_rotina(nome_atividade, 30);

  for (let i = 1; i <= 3; i++) {
    var _t0 = "Repetição " + i;
    mostrar(_t0);
    let forca = ler_sensor("pressao");
    registrar_dado("grip", forca);
    esperar(2);
  }

  gerar_relatorio(paciente);
}

main();
```

**Características:**

- Runtime completo com todas as 10 funções nativas
- Código do usuário encapsulado em `async function main()`
- TAC aplicado na concatenação de strings
- Execução automática com `main()`

---

**Resumo da Geração de Código:**

✅ **Linguagem-alvo**: JavaScript ES2015+  
✅ **Pipeline completo**: Léxico → Sintático → Semântico → Codegen  
✅ **TAC implementado**: Expressões complexas decompostas  
✅ **Funções nativas**: 10 funções do domínio terapêutico  
✅ **Código executável**: Standalone, sem dependências externas

Para mais detalhes sobre a implementação do compilador, consulte a [Documentação do Compilador](documentacao-compilador.md).

---

## 10. Uso da Linguagem com Assistente IA

A IDE RehabSense integra um assistente de IA conversacional que utiliza a linguagem Physio Lang para gerar código automaticamente a partir de descrições em linguagem natural.

### 10.1. Funcionalidade do Assistente IA

O assistente IA permite que terapeutas criem atividades de reabilitação descrevendo o exercício desejado em português, sem necessidade de conhecimento técnico da sintaxe da linguagem.

**Principais funcionalidades:**

- **Conversa em Linguagem Natural**: Descreva o exercício desejado em português e o assistente interpreta suas necessidades
- **Coleta Interativa de Parâmetros**: O assistente pergunta sobre detalhes como repetições, tempo, tipo de preensão e nível de dificuldade
- **Geração Automática de Código**: Após coletar as informações, o assistente gera código Physio Lang automaticamente
- **Contexto de Pacientes**: Possibilidade de associar a atividade a um paciente específico mencionando-o com `@`

### 10.2. Exemplo de Uso com IA

**Prompt do usuário:**

```
Crie uma atividade de preensão com bolinha de borracha para o paciente @Mateus.
A atividade deve ter 3 repetições, com preensão de força e preensão tripod.
```

**Código Physio Lang gerado automaticamente:**

```phy
// Código gerado a partir do agente da IDE

// Atividade de terapia para preensão com bolinha de borracha
nome_atividade = "Exercício de Preensão com Bolinha de Borracha"
paciente = "Mateus"
repeticoes = 0

iniciar_rotina(nome_atividade, 60)
mostrar("Iniciando atividade...")

para i de 1 ate 3 {
    mostrar("Repetição " + i)

    // Passo 1: Realizar preensão - Tipo: preensão de força
    mostrar("Agarre a bolinha de borracha com força")
    forca = ler_sensor("pressao")
    registrar_dado("grip_power", forca)

    // Passo 2: Manter a preensão por 10 segundos
    mostrar("Mantenha a preensão por 10 segundos")
    para t de 1 ate 10 {
        forca = ler_sensor("pressao")
        mostrar("Tempo: " + t + "s")
        esperar(1)
    }

    // Passo 3: Soltar a bolinha de borracha
    mostrar("Solte a bolinha de borracha")
    esperar(2)

    // Passo 4: Realizar preensão - Tipo: preensão tripod
    mostrar("Segure a bolinha usando a técnica de preensão triplo com três dedos")
    forca = ler_sensor("pressao")
    registrar_dado("grip_tripod", forca)

    // Passo 5: Manter a preensão triplo por 5 segundos
    mostrar("Mantenha a preensão triplo por 5 segundos")
    para t de 1 ate 5 {
        forca = ler_sensor("pressao")
        mostrar("Tempo: " + t + "s")
        esperar(1)
    }

    // Passo 6: Soltar a bolinha de borracha
    mostrar("Solte a bolinha de borracha")
    esperar(2)
}

gerar_relatorio(paciente)
```

### 10.3. Fluxo de Geração com IA

1. **Usuário descreve a atividade** em linguagem natural através do chat da IDE
2. **Assistente IA analisa** a intenção e coleta informações adicionais se necessário
3. **IA gera código Physio Lang** automaticamente seguindo as especificações
4. **Código é validado** pelo compilador (análise léxica, sintática e semântica)
5. **Código é exibido** na IDE para revisão e edição pelo terapeuta
6. **Código pode ser executado** ou salvo como atividade

### 10.4. Vantagens do Uso com IA

- **Acessibilidade**: Terapeutas sem conhecimento técnico podem criar atividades complexas
- **Produtividade**: Geração rápida de código estruturado e correto
- **Consistência**: Código gerado segue padrões e boas práticas da linguagem
- **Personalização**: Código gerado pode ser editado manualmente após a geração

Para mais detalhes sobre a integração com IA, consulte a [Documentação da IDE - Versão 3](ide_versao3.md#5-criação-de-atividades-com-assistente-ia).

---

## 11. Exemplos e Testes da Linguagem

Esta seção apresenta exemplos práticos de código Physio Lang, desde exemplos básicos até casos de uso avançados, além de referências aos arquivos de teste disponíveis no repositório.

### 10.1. Exemplo Básico - Verificação de Pontuação

```phy
// Verifica a pontuação de um exame de paciente.

numero pontuacao_corte = 75.5
numero pontuacao_paciente = 82

se (pontuacao_paciente >= pontuacao_corte e pontuacao_paciente <= 100) {
    mostrar("Paciente atingiu a pontuação esperada.")
} senao {
    mostrar("Recomendar exercícios adicionais.")
}
```

**Arquivo de referência:** `testes/pseudocodigos/exemplo1.phy`

---

### 10.2. Exemplo Intermediário - Rotina de Avaliação Completa

```phy
// Exemplo completo de programa Physio Lang

numero idade = 30
texto nome = "Paulo"
lista notas = []

mostrar("Iniciando rotina de avaliação...")
iniciar_rotina("Preensão manual", 60)

para i de 0 ate 3 {
    mostrar("Leitura " + i)
    numero forca = ler_sensor("pressao")
    registrar_dado("pressao", forca)
    adicionar(notas, forca)
    esperar(2)
}

numero media = (notas[0] + notas[1] + notas[2] + notas[3]) / 4

se media > 50 {
    mostrar("Força adequada: " + media)
}
senao {
    mostrar("Força insuficiente: " + media)
}

gerar_relatorio(nome)
```

**Arquivo de referência:** Exemplo completo da documentação

---

### 10.3. Exemplo Avançado - Atividade com Múltiplas Preensões

```phy
// Código gerado a partir do agente da IDE

// Atividade de terapia para preensão com bolinha de borracha
nome_atividade = "Exercício de Preensão com Bolinha de Borracha"
paciente = "Mateus"
repeticoes = 0

iniciar_rotina(nome_atividade, 60)
mostrar("Iniciando atividade...")

para i de 1 ate 3 {
    mostrar("Repetição " + i)

    // Passo 1: Realizar preensão - Tipo: preensão de força
    mostrar("Agarre a bolinha de borracha com força")
    forca = ler_sensor("pressao")
    registrar_dado("grip_power", forca)

    // Passo 2: Manter a preensão por 10 segundos
    mostrar("Mantenha a preensão por 10 segundos")
    para t de 1 ate 10 {
        forca = ler_sensor("pressao")
        mostrar("Tempo: " + t + "s")
        esperar(1)
    }

    // Passo 3: Soltar a bolinha de borracha
    mostrar("Solte a bolinha de borracha")
    esperar(2)

    // Passo 4: Realizar preensão - Tipo: preensão tripod
    mostrar("Segure a bolinha usando a técnica de preensão triplo com três dedos")
    forca = ler_sensor("pressao")
    registrar_dado("grip_tripod", forca)

    // Passo 5: Manter a preensão triplo por 5 segundos
    mostrar("Mantenha a preensão triplo por 5 segundos")
    para t de 1 ate 5 {
        forca = ler_sensor("pressao")
        mostrar("Tempo: " + t + "s")
        esperar(1)
    }

    // Passo 6: Soltar a bolinha de borracha
    mostrar("Solte a bolinha de borracha")
    esperar(2)
}

gerar_relatorio(paciente)
```

**Arquivo de referência:** `testes/testes_validos/teste1.phy`

---

### 10.4. Arquivos de Teste Disponíveis

O repositório contém diversos arquivos de teste organizados em diferentes categorias:

#### 10.4.1. Pseudocódigos de Exemplo (`/testes/pseudocodigos/`)

- **`exemplo1.phy`**: Verificação de pontuação de exame
- **`exemplo2.phy`**: Exemplo de progressão aritmética
- **`exemplo3.phy`**: Exemplo de verificação de dígitos
- **`exemplo4.phy`**: Exemplo adicional de uso da linguagem
- **`exemplo5.phy`**: Exemplo adicional de uso da linguagem
- **`exemplo6.phy`**: Exemplo adicional de uso da linguagem

#### 10.4.2. Testes Válidos (`/testes/testes_validos/`)

Arquivos que compilam e executam corretamente:

- **`teste1.phy`**: Atividade completa de preensão com múltiplas etapas
- **`teste2.phy`**: Teste de estruturas de controle
- **`teste3.phy`**: Teste de manipulação de listas
- **`teste4.phy`**: Teste de funções nativas

#### 10.4.3. Testes com Erros (`/testes/testes_invalidados/`)

Arquivos que contêm erros intencionais para validação do compilador:

- **`teste1.phy`** até **`teste8.phy`**: Diferentes tipos de erros léxicos, sintáticos e semânticos

#### 10.4.4. Exemplos com Erros (`/testes/`)

- **`exemplo1_menor_tres_erro.phy`**: Exemplo com erros sintáticos (falta de operadores, blocos não fechados)
- **`exemplo2_pa_erro.phy`**: Exemplo com erros em progressão aritmética
- **`exemplo3_contem_digito_erro.phy`**: Exemplo com erros em verificação de dígitos

### 10.5. Como Executar os Testes

Para testar os exemplos, utilize o compilador Physio Lang:

```bash
# Compilar um arquivo de teste
python src/codegen.py testes/pseudocodigos/exemplo1.phy

# O código JavaScript gerado será salvo em:
# testes/logs_execucao/codigo_gerado.js
```

### 10.6. Logs de Execução

Os logs de execução são salvos em `/testes/logs_execucao/`:

- **`tokens.txt`**: Tokens gerados pelo analisador léxico
- **`arvore_sintatica.txt`**: Árvore sintática gerada pelo parser
- **`tabela_simbolos.txt`**: Tabela de símbolos gerada pelo analisador semântico
- **`erros.txt`**: Erros léxicos detectados
- **`erros_parser.txt`**: Erros sintáticos detectados
- **`erros_semanticos.txt`**: Erros semânticos detectados
- **`codigo_gerado.js`**: Código JavaScript gerado pelo transpiler
- **`execucoes.txt`**: Histórico de execuções do lexer
- **`execucoes_parser.txt`**: Histórico de execuções do parser
- **`execucoes_semantico.txt`**: Histórico de execuções do analisador semântico

Para mais informações sobre os testes e exemplos, consulte os arquivos na pasta `/testes/` do repositório.
