# Analisador Léxico (Lexer)

## Sumário

1. [Introdução](#1-introdução)
2. [Implementação](#2-implementação)

   - 2.1. [Definição de Tokens](#21-definição-de-tokens)

3. [Testes e Validação](#3-testes-e-validação)

   - 3.1. [Casos de Sucesso](#31-casos-de-sucesso)
   - 3.2. [Casos de Erro (Exceções Léxicas)](#32-casos-de-erro-exceções-léxicas)

4. [Logs de Execução](#4-logs-de-execução)
5. [Como Executar](#5-como-executar)
6. [Vídeo Demonstrativo](#6-vídeo-demonstrativo)

## 1. Introdução

O **Analisador Léxico**, ou _Lexer_, é o primeiro componente do compilador da linguagem **Physio Lang (.phy)**. Sua principal responsabilidade é ler o código-fonte (um arquivo `.phy`) e convertê-lo em uma sequência de unidades lógicas chamadas **tokens**.

Cada token representa um elemento fundamental da linguagem, como:

- **Palavras-chave** (ex: `se`, `para`)
- **Identificadores** (nomes de variáveis)
- **Números**, **operadores** (ex: `+`, `=`)
- **Delimitadores** (ex: `{`, `}`)

Essa sequência de tokens é então repassada para o **Analisador Sintático (Parser)**, que verifica se a ordem dos tokens forma uma estrutura válida de acordo com a gramática da linguagem.

## 2. Implementação

O analisador léxico foi implementado em **Python**, no arquivo `src/lexer.py`. Ele utiliza uma abordagem baseada em **regras** para percorrer o código caractere por caractere, agrupando-os em **lexemas** e classificando-os nos tipos de tokens definidos.

### 2.1. Definição de Tokens

Os tokens reconhecidos estão alinhados com a especificação da linguagem. A lista completa pode ser encontrada na [Documentação da Linguagem Physio Lang](./documentacao-linguagem.md#tabela-de-tokens).

Principais tipos de tokens:

- **Palavras-chave:** `TIPO_NUMERO`, `PALAVRA_SE`, `PALAVRA_ENQUANTO`, `FUNCAO_MOSTRAR`, etc.
- **Identificadores:** `IDENTIFICADOR` (nomes de variáveis)
- **Literais:** `NUMERO` (valores numéricos), `TEXTO` (strings)
- **Operadores:** `OPERADOR_ATRIBUICAO`, `OPERADOR_SOMA`, `OPERADOR_MAIOR_IGUAL`, etc.
- **Delimitadores:** `DELIMITADOR_ABRE_BLOCO`, `DELIMITADOR_FECHA_PARENTESES`, etc.
- **Comentários:** `DELIMITADOR_COMENTARIO` (identificados e descartados pelo lexer)

## 3. Testes e Validação

Para garantir a corretude e robustez do lexer, foi criada uma **suíte de testes** com vários arquivos `.phy`, cobrindo tanto **casos de sucesso** quanto **casos de erro**.

Os testes executam `lexer.py` sobre arquivos da pasta `testes/pseudocodigos/`, e os resultados (tokens ou erros) são gravados em `testes/logs_execucao/`.

### 3.1. Casos de Sucesso

#### Exemplo 1: Estrutura Condicional (`exemplo1.phy`)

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

**Saída de Tokens:**

```
(TIPO_NUMERO numero 3)
(IDENTIFICADOR pontuacao_corte 3)
(OPERADOR_ATRIBUICAO = 3)
(NUMERO 75.5 3)
...
```

#### Exemplo 2: Laço de Repetição `enquanto` (`exemplo2.phy`)

```phy
// Simula um exercício de repetição.
numero contador = 0
numero max_repeticoes = 5

mostrar("Iniciando exercício de 5 repetições.")

enquanto (contador < max_repeticoes) {
    contador = contador + 1
    mostrar("Executando repetição numero:")
    mostrar(contador)
}

mostrar("Exercício finalizado.")
```

**Saída de Tokens:**

```
(TIPO_NUMERO numero 3)
(IDENTIFICADOR contador 3)
(OPERADOR_ATRIBUICAO = 3)
(NUMERO 0 3)
...
```

### 3.2. Casos de Erro (Exceções Léxicas)

#### Exemplo 4: Caractere Não Reconhecido (`exemplo4.phy`)

```phy
// Erro: Uso do caractere '&' que não é reconhecido.
se (pontuacao_paciente >= pontuacao_corte && pontuacao_paciente <= 100) {
```

**Saída de Erro:**

```
Erro: Caractere não reconhecido '&' na linha 8
```

_Análise:_ o caractere `&` (parte de `&&`) é inválido, pois a linguagem usa a palavra-chave `e`.

#### Exemplo 5: String Não Terminada (`exemplo5.phy`)

```phy
mostrar("Iniciando exercício de 5 repetições.
)
```

**Saída de Erro:**

```
Erro: String não terminada na linha 7
```

_Análise:_ o lexer detectou uma quebra de linha antes das aspas duplas de fechamento.

#### Exemplo 6: Número Malformado (`exemplo6.phy`)

```phy
numero versao_protocolo = 1.2.3 // Erro: múltiplos pontos
```

**Saída de Erro:**

```
Erro: Número malformado na linha 6
```

_Análise:_ um número só pode conter um separador decimal.

---

## 4. Logs de Execução

Todos os testes realizados (sucesso ou erro) são registrados em `testes/logs_execucao/execucoes.txt`, servindo como histórico de validação do componente.

**Trecho do Log:**

```
[2025-10-29T17:21:19.857328] Arquivo: testes/pseudocodigos/exemplo1.phy | Status: SUCESSO | Detalhes: 31 tokens gerados.
[2025-10-29T17:21:57.378378] Arquivo: testes/pseudocodigos/exemplo4.phy | Status: ERRO LÉXICO | Detalhes: Caractere não reconhecido '&' na linha 8
[2025-10-29T17:22:04.758220] Arquivo: testes/pseudocodigos/exemplo6.phy | Status: ERRO LÉXICO | Detalhes: Número malformado na linha 6
```

## 5. Como Executar

Com o Python 3 instalado na máquina e o repositório clonado, é possível executar o analisador léxico diretamente pelo terminal para testar um arquivo `.phy`.

Execute o comando abaixo na raiz do repositório, passando o caminho do arquivo de código como argumento:

```bash
python src/lexer.py testes/pseudocodigos/exemplo1.phy
```

O script `lexer.py` irá analisar o arquivo, imprimir no console se a análise foi um sucesso ou um erro, e salvará os resultados detalhados (tokens ou mensagens de erro) nos arquivos de log localizados em `testes/logs_execucao/`.

## 6. Vídeo Demonstrativo

Para entender o funcionamento do analisador léxico na prática, assista ao vídeo abaixo:

🎥 [Vídeo Demonstrativo do Analisador Léxico](https://youtu.be/8T5-FQykooU)
