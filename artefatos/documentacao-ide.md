# Documentação da IDE RehabSense

## Sumário
1. [Visão Geral](#1-visão-geral)
2. [Arquitetura da Aplicação](#2-arquitetura-da-aplicação)
3. [Uso do Compilador em Tempo de Desenvolvimento](#3-uso-do-compilador-em-tempo-de-desenvolvimento)
4. [Implementação do Vibe Coding (IA) na IDE](#4-implementação-do-vibe-coding-ia-na-ide)
5. [Frontend](#5-frontend)
6. [Backend](#6-backend)
7. [APIs Internas](#7-apis-internas)
8. [Editor de Código](#8-editor-de-código)
9. [Regras de Feedback em Tempo Real](#9-regras-de-feedback-em-tempo-real)
10. [Padrões de UX Aplicados](#10-padrões-de-ux-aplicados)
11. [Telas Principais](#11-telas-principais)
12. [Estrutura de Testes](#12-estrutura-de-testes)
13. [Setup para Desenvolvimento](#13-setup-para-desenvolvimento)
14. [Roadmap / Pendências](#14-roadmap--pendências)

---

## 1. Visão Geral

A **IDE RehabSense** é um ambiente de desenvolvimento integrado projetado especificamente para terapeutas ocupacionais e profissionais de saúde. Seu objetivo principal é abstrair a complexidade da programação, permitindo a criação, configuração e monitoramento de exercícios de reabilitação para a luva sensorial RehabSense através de uma linguagem de domínio específico (Physio Lang).

### Tecnologias Utilizadas

#### Frontend
O desenvolvimento da interface do usuário utiliza uma stack moderna baseada em React, focada em performance e experiência do usuário:
- **Framework**: Next.js 16 (React 19).
- **Estilização**: Tailwind CSS com componentes primitivos do Radix UI (Shadcn/UI).
- **Gerenciamento de Estado**: Zustand e Jotai para gerenciamento de estado global e atômico.
- **Gerenciamento de Dados**: React Query (@tanstack/react-query) para cache e sincronização com o backend.
- **Visualização de Dados**: Recharts para gráficos de desempenho dos pacientes.
- **Validação de Formulários**: React Hook Form integrado com Zod.

#### Backend
O servidor da aplicação foi construído para ser robusto e escalável, servindo como ponte entre a interface, o banco de dados e o núcleo do compilador:
- **Framework**: FastAPI (Python), escolhido pela alta performance e facilidade de integração com os módulos do compilador em Python.
- **Banco de Dados**: PostgreSQL.
- **ORM**: SQLAlchemy para mapeamento objeto-relacional.
- **Migrações**: Alembic para versionamento de esquema de banco de dados.
- **Autenticação**: JWT (JSON Web Tokens) com python-jose e passlib.
- **IA/LLM**: Integração com OpenAI via LangGraph para orquestração de fluxos conversacionais.

#### Comunicação
A comunicação entre o Frontend e o Backend ocorre via **HTTP/REST**. O Frontend consome endpoints JSON expostos pelo FastAPI. A comunicação com o compilador é interna ao Backend (chamada de funções Python diretas), exposta para o Frontend via endpoints específicos de análise e compilação.

---

## 2. Arquitetura da Aplicação

A arquitetura segue o padrão de **microsserviços** (conceitual, estruturado em módulos independentes) com separação clara de responsabilidades.

### Diagrama de Componentes

<div align="center">

_Figura 1: Arquitetura do Sistema e Fluxo de Dados_

![Diagrama de Blocos](../assets/arquitetura-sistema/diagrama%20blocos.png)

_Fonte: Autores (2025)._

</div>

1.  **Camada de Apresentação (Frontend)**:
    *   **Editor de Código**: Componente central que oferece syntax highlighting, numeração de linhas e feedback visual de erros.
    *   **Painel de Pacientes**: Gestão de cadastros e histórico clínico.
    *   **Painel de Atividades**: Interface para criação assistida (GUI) ou manual (Código) de exercícios.
    *   **Dashboard**: Visualização de métricas e progresso dos tratamentos.

2.  **Camada de Serviço (Backend)**:
    *   **API Gateway**: Roteamento de requisições e validação de autenticação.
    *   **Serviço de Compilação**: Módulo interno (`app/services`) que implementa a lógica do compilador (`lexer_phy.py`, `parser_phy.py`, `semantic_phy.py`).
    *   **Serviço de IA (Vibe Coding)**: Processa linguagem natural para gerar código Physio Lang.
    *   **Serviço de Dados**: CRUDs para persistência de usuários, pacientes, atividades e resultados.

---

## 3. Uso do Compilador em Tempo de Desenvolvimento

A integração do compilador Physio Lang na IDE permite feedback imediato ao terapeuta, garantindo que os exercícios criados sejam sintática e semanticamente corretos antes de serem enviados para o hardware.

### Fluxo "Ao Digitar" e "Ao Salvar"

1.  **Escrita**: O usuário digita o código no editor da IDE.
2.  **Requisição**: O Frontend envia o código fonte para endpoints específicos no Backend.
3.  **Processamento**: O Backend invoca as classes do compilador (`Lexer`, `Parser`, `SemanticAnalyzer`).
4.  **Resposta**: O Backend retorna uma estrutura JSON contendo ou o sucesso (com tokens/AST) ou uma lista de erros com linha, coluna e mensagem descritiva.

### Detecção de Erros e Análise Semântica

O analisador semântico verifica a consistência lógica do código. Ele garante que variáveis recebam valores compatíveis com seus tipos declarados, identifica o uso de variáveis não inicializadas e valida o escopo em blocos e funções.

Quando um erro é detectado, a IDE exibe um feedback visual claro, destacando a linha problemática e fornecendo uma mensagem explicativa, conforme ilustrado abaixo:

<div align="center">

_Figura 2: Detecção de Erro Semântico na IDE_

![Erro Semântico Detectado](../assets/ide/ide3_2.png)

_Fonte: Autores (2025)._

</div>

### Geração de Código (Transpilação)

Após a validação bem-sucedida pelo analisador semântico, o código Physio Lang é transpilado para JavaScript executável. Este código gerado inclui a biblioteca runtime necessária para interagir com a API do hardware RehabSense (`window.RehabHardware`).

**Funcionalidades do Código Gerado:**
- **Runtime/Biblioteca Padrão**: Funções auxiliares como `mostrar()`, `ler()`, `esperar()`.
- **Interface com Hardware**: Integração direta com a luva.
- **Modo Simulado**: Suporte à execução sem hardware conectado para fins de teste.

<div align="center">

_Figura 3: Compilação Bem-sucedida e Código JavaScript Gerado_

![Compilação Bem-sucedida](../assets/ide/ide3_3.png)

_Fonte: Autores (2025)._

</div>

### Endpoints Relevantes

*   `POST /api/lexer/analyze`: Realiza a análise léxica. Retorna a lista de tokens.
*   `POST /api/parser/analyze`: Realiza a análise sintática (AST).
*   `POST /api/compiler/compile`: Executa o pipeline completo e retorna o código JavaScript.

---

## 4. Implementação do Vibe Coding (IA) na IDE

O recurso de **Vibe Coding** atua como um "Copilot Terapêutico", permitindo que profissionais criem estruturas de código complexas utilizando apenas comandos em português.

### Funcionamento do Assistente

A IDE integra um assistente de IA conversacional que guia o terapeuta na criação de exercícios. O processo segue um fluxo interativo:
1.  **Conversa em Linguagem Natural**: O terapeuta descreve o exercício (ex: "Crie um exercício para pinça fina").
2.  **Coleta Interativa**: O assistente solicita detalhes faltantes (repetições, tempo, dificuldade).
3.  **Confirmação**: A IA apresenta um resumo dos parâmetros para validação do usuário.
4.  **Geração Automática**: Após o aceite, o código Physio Lang é gerado e inserido no editor.

### Fluxo Visual de Criação com IA

O fluxo abaixo demonstra a interação do usuário com o assistente, desde o início da conversa até a geração do código final:

<div align="center">

_Figura 4: Início da interação com o Assistente de IA_

![Criação de Atividade com IA - Parte 1](../assets/ide/criar_com_ia1.png)

_Figura 5: Descrição do exercício em linguagem natural_

![Criação de Atividade com IA - Parte 2](../assets/ide/criar_com_ia2.png)

_Figura 6: Processamento e confirmação dos parâmetros_

![Criação de Atividade com IA - Parte 3](../assets/ide/criar_com_ia3.png)

_Figura 7: Código gerado inserido automaticamente no editor_

![Criação de Atividade com IA - Parte 4](../assets/ide/criar_com_ia4.png)

_Fonte: Autores (2025)._

</div>

Após a geração, o exercício fica disponível na lista de atividades.

<div align="center">

_Figura 8: Atividade criada via IA_

![Resultado IA](../assets/ide/atividade_ia.png)

_Fonte: Autores (2025)._

</div>

### Controles e Limites
Para garantir a segurança clínica:
*   A IA é instruída via *System Prompt* a aderir estritamente à sintaxe da Physio Lang.
*   Todo código gerado deve passar obrigatoriamente pelo validador do compilador antes de ser salvo, garantindo que "alucinações" da IA não gerem código executável inválido.

---

## 5. Frontend

### Estrutura de Pastas (`src/ide/frontend`)
*   `/app`: Páginas e rotas da aplicação (Next.js App Router).
    *   `/activities`: Telas de listagem e criação de atividades.
    *   `/patients`: Gestão de pacientes.
    *   `/login`: Autenticação.
*   `/components`: Componentes reutilizáveis.
    *   `/ui`: Componentes base (botões, inputs) do Design System.
    *   `CodeEditor.tsx`: Wrapper do editor de código.
*   `/services`: Camada de integração com a API (Axios).
*   `/store`: Gerenciamento de estado (Zustand/Jotai).
*   `/hooks`: Custom hooks para lógicas complexas (ex: `useActivityExecution`).

### Componentes Principais
*   **Editor de Código**: Integração de editor de texto com suporte a numeração de linhas e highlight simples. Responsável por capturar o input do terapeuta.
*   **SourceCodeModal**: Modal que exibe o código JavaScript gerado após a compilação bem-sucedida, permitindo validação final.
*   **Painel de Feedback**: Área dedicada à exibição de mensagens de sucesso ou erros de compilação retornados pelo Backend.

### Arquitetura Frontend Detalhada

A arquitetura do frontend segue o padrão **Component-Based Architecture** com separação clara de responsabilidades:

#### Camadas da Aplicação

1. **Camada de Apresentação (`/app`)**
   - Páginas Next.js usando App Router
   - Rotas dinâmicas para recursos específicos (`[id]`)
   - Layouts compartilhados e providers globais

2. **Camada de Componentes (`/components`)**
   - Componentes de UI base (Shadcn/UI)
   - Componentes de negócio (CodeEditor, SourceCodeModal)
   - Componentes de layout (Header, Sidebar)
   - Componentes de visualização (Charts)

3. **Camada de Lógica (`/hooks`)**
   - Custom hooks para lógicas reutilizáveis
   - Hooks de compilação (`useCompiler`, `useLexicalAnalysis`, `useSyntacticAnalysis`)
   - Hooks de dados (`useActivitiesList`, `usePatientsList`)
   - Hooks de formulários (`useActivityCreateForm`, `useLoginForm`)

4. **Camada de Serviços (`/services`)**
   - Integração com API REST via Axios
   - Abstração de chamadas HTTP
   - Tratamento de erros centralizado

5. **Camada de Estado (`/store`)**
   - Zustand para estado global
   - Jotai para estado atômico
   - React Query para cache de dados do servidor

---

## 6. Backend

### Estrutura de Pastas (`src/ide/backend`)
*   `/app/api/endpoints`: Controladores das rotas.
    *   `compiler.py`, `lexer.py`, `parser.py`: Wrappers para o núcleo do compilador.
    *   `chat.py`: Integração com LLMs.
*   `/app/core`: Configurações centrais, segurança e dependências.
*   `/app/models`: Modelos do SQLAlchemy (tabelas do banco).
*   `/app/schemas`: Schemas Pydantic para validação de entrada/saída (DTOs).
*   `/alembic`: Scripts de migração de banco de dados.

### Integração com o Compilador
O Backend utiliza serviços dedicados localizados em `app/services` (`lexer_phy.py`, `parser_phy.py`, `semantic_phy.py`) que implementam a lógica de compilação da linguagem Physio Lang. Estes serviços expõem as funcionalidades de análise léxica, sintática, semântica e geração de código para serem consumidas pelos endpoints da API.

### Integração com Banco de Dados
Utiliza-se PostgreSQL. O acesso é feito via SQLAlchemy (assíncrono).
*   **Persistência**: Scripts de atividades (`.phy`) são salvos como texto na tabela de atividades, juntamente com metadados (nome, descrição, ID do terapeuta).
*   **Histórico**: Resultados das execuções dos pacientes são armazenados para geração de relatórios.

### Arquitetura Backend Detalhada

A arquitetura do backend segue o padrão **Layered Architecture** com separação de responsabilidades:

#### Camadas da Aplicação

1. **Camada de API (`/app/api/endpoints`)**
   - Rotas REST organizadas por recurso
   - Validação de entrada via Pydantic schemas
   - Tratamento de erros HTTP padronizado

2. **Camada de Serviços (`/app/services`)**
   - Lógica de negócio isolada
   - Integração com compilador (wrappers)
   - Integração com IA (LangGraph, OpenAI)
   - Geração de código Physio Lang

3. **Camada de Dados (`/app/crud`)**
   - Operações CRUD genéricas e específicas
   - Abstração de acesso ao banco de dados
   - Queries otimizadas

4. **Camada de Modelos (`/app/models`)**
   - Modelos SQLAlchemy (ORM)
   - Relacionamentos entre entidades
   - Validações de dados

5. **Camada de Schemas (`/app/schemas`)**
   - Schemas Pydantic para validação
   - DTOs de entrada e saída
   - Serialização de dados

---

## 7. APIs Internas

A IDE expõe uma API REST completa para comunicação entre frontend e backend. Todos os endpoints seguem o padrão RESTful e retornam JSON.

### Endpoints de Compilação

#### 7.1. Análise Léxica

**Endpoint:** `POST /api/lexer/analyze`  
**Autenticação:** Não requerida  
**Descrição:** Realiza análise léxica do código Physio Lang, retornando tokens ou erros léxicos.

**Request:**
```json
{
  "code": "numero x = 10\nmostrar(\"Olá!\")",
  "filename": "exercicio.phy"
}
```

**Response (Sucesso):**
```json
{
  "success": true,
  "tokens": [
    {"tipo": "TIPO_NUMERO", "valor": "numero", "linha": 1},
    {"tipo": "IDENTIFICADOR", "valor": "x", "linha": 1},
    {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
    {"tipo": "NUMERO", "valor": 10, "linha": 1},
    {"tipo": "PROCEDIMENTO_MOSTRAR", "valor": "mostrar", "linha": 2},
    {"tipo": "DELIMITADOR_ABRE_PARENTESES", "valor": "(", "linha": 2},
    {"tipo": "TEXTO", "valor": "Olá!", "linha": 2},
    {"tipo": "DELIMITADOR_FECHA_PARENTESES", "valor": ")", "linha": 2}
  ],
  "token_count": 8,
  "filename": "exercicio.phy"
}
```

**Response (Erro):**
```json
{
  "success": false,
  "error": "String não terminada na linha 1",
  "error_line": 1,
  "filename": "exercicio.phy"
}
```

---

#### 7.2. Análise Sintática

**Endpoint:** `POST /api/parser/analyze`  
**Autenticação:** Não requerida  
**Descrição:** Realiza análise sintática completa (léxica + sintática), retornando AST ou erros.

**Request:**
```json
{
  "code": "numero x = 10\nse x > 5 {\n    mostrar(\"Maior\")\n}",
  "filename": "teste.phy"
}
```

**Response (Sucesso):**
```json
{
  "success": true,
  "ast": {
    "tipo": "Programa",
    "instrucoes": [
      {
        "tipo": "Declaracao",
        "tipo_variavel": "numero",
        "identificador": "x",
        "expressao": {
          "tipo": "Literal",
          "valor": 10,
          "tipo_literal": "numero"
        }
      },
      {
        "tipo": "Se",
        "condicao": {
          "tipo": "ExpressaoBinaria",
          "operador": ">",
          "esquerda": {"tipo": "Identificador", "nome": "x"},
          "direita": {"tipo": "Literal", "valor": 5, "tipo_literal": "numero"}
        },
        "bloco_se": [
          {
            "tipo": "ChamadaFuncao",
            "nome": "mostrar",
            "argumentos": [
              {"tipo": "Literal", "valor": "Maior", "tipo_literal": "texto"}
            ]
          }
        ]
      }
    ]
  },
  "filename": "teste.phy"
}
```

**Response (Erro):**
```json
{
  "success": false,
  "error": "Esperado DELIMITADOR_FECHA_BLOCO, encontrado EOF",
  "error_line": 3,
  "error_type": "sintatico",
  "filename": "teste.phy"
}
```

---

#### 7.3. Compilação Completa

**Endpoint:** `POST /api/compiler/compile`  
**Autenticação:** Não requerida  
**Descrição:** Executa pipeline completo (léxico → sintático → semântico → geração) e retorna código JavaScript.

**Request:**
```json
{
  "source_code": "numero x = 10\nse x > 5 {\n    mostrar(\"Maior\")\n}"
}
```

**Response (Sucesso):**
```json
{
  "success": true,
  "javascript_code": "async function main() {\n  let x = 10;\n  var _t0 = x > 5;\n  if (_t0) {\n    mostrar(\"Maior\");\n  }\n}\n\nmain().catch(console.error);",
  "ast_nodes": 3
}
```

**Response (Erro):**
```json
{
  "success": false,
  "error": "[Linha 1] Erro semântico: tipo incompatível: esperado 'numero', mas expressão retorna 'texto'",
  "error_line": 1,
  "error_type": "semantico"
}
```

---

### Endpoints de Autenticação

#### 7.4. Login

**Endpoint:** `POST /api/auth/login`  
**Autenticação:** Não requerida  
**Descrição:** Autentica usuário e retorna token JWT.

**Request:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**Response (Sucesso):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@rehabsense.com",
    "role": 1
  }
}
```

---

### Endpoints de Recursos

#### 7.5. Atividades

**Listar Atividades:** `GET /api/activities`  
**Criar Atividade:** `POST /api/activities`  
**Obter Atividade:** `GET /api/activities/{id}`  
**Atualizar Atividade:** `PUT /api/activities/{id}`  
**Deletar Atividade:** `DELETE /api/activities/{id}`

#### 7.6. Pacientes

**Listar Pacientes:** `GET /api/patients`  
**Criar Paciente:** `POST /api/patients`  
**Obter Paciente:** `GET /api/patients/{id}`  
**Atualizar Paciente:** `PUT /api/patients/{id}`  
**Deletar Paciente:** `DELETE /api/patients/{id}`

#### 7.7. Chat (Vibe Coding)

**Criar Sessão:** `POST /api/chat/sessions`  
**Enviar Mensagem:** `POST /api/chat/sessions/{session_id}/messages`  
**Gerar Atividade:** `POST /api/chat/generate-activity`

**Exemplo de Request para Gerar Atividade:**
```json
{
  "description": "Crie uma atividade de preensão com bolinha de borracha",
  "patient_id": 1,
  "repetitions": 3,
  "duration": 60
}
```

**Response:**
```json
{
  "success": true,
  "activity_code": "nome_atividade = \"Exercício de Preensão\"\n...",
  "activity_name": "Exercício de Preensão com Bolinha",
  "steps": [
    {"step_number": 1, "description": "Agarre a bolinha"},
    {"step_number": 2, "description": "Mantenha por 10 segundos"}
  ]
}
```

---

### Documentação Interativa

A API possui documentação interativa disponível via Swagger UI:

- **URL:** `http://localhost:8000/docs`
- **Formato:** OpenAPI 3.0
- **Recursos:** Teste de endpoints diretamente no navegador

---

## 8. Editor de Código

O editor de código da IDE RehabSense é um componente customizado desenvolvido especificamente para a linguagem Physio Lang, oferecendo uma experiência de edição otimizada para terapeutas.

### 8.1. Implementação Técnica

**Bibliotecas Utilizadas:**
- **React**: Framework base para construção do componente
- **TypeScript**: Tipagem estática para maior segurança
- **Tailwind CSS**: Estilização e layout responsivo
- **Sem bibliotecas externas de editor**: O editor foi implementado do zero para ter controle total sobre o comportamento

**Arquitetura do Componente:**
O editor utiliza uma técnica de **overlay de sintaxe**, onde:
1. Um `<textarea>` transparente captura a entrada do usuário
2. Uma camada de highlight sobreposta exibe a sintaxe colorida
3. Uma camada de numeração de linhas sincronizada com o scroll

### 8.2. Funcionalidades Implementadas

#### Syntax Highlighting
- **Palavras reservadas**: `numero`, `texto`, `logico`, `lista`, `se`, `senao`, `para`, `enquanto`
- **Operadores lógicos**: `e`, `ou`, `nao`
- **Funções nativas**: `mostrar`, `ler_sensor`, `esperar`, `tamanho`, `adicionar`, `remover`
- **Valores literais**: `verdadeiro`, `falso`
- **Strings**: Destaque para textos entre aspas
- **Comentários**: Destaque para linhas iniciadas com `//`

#### Numeração de Linhas
- Numeração automática sincronizada com o conteúdo
- Scroll sincronizado entre editor e numeração
- Destaque visual da linha atual

#### Destaque de Erros
- Linha com erro destacada com fundo vermelho translúcido
- Scroll automático para linha de erro quando detectado
- Feedback visual imediato

#### Recursos de Edição
- **Tab**: Insere indentação (2 espaços)
- **Scroll sincronizado**: Todas as camadas se movem juntas
- **Placeholder**: Mensagem quando editor está vazio
- **Desabilitado**: Estado para quando código está sendo compilado

### 8.3. Estrutura do Componente

```typescript
interface CodeEditorProps {
  value: string;              // Código atual
  onChange: (value: string) => void;  // Callback de mudança
  errorLine?: number | null;  // Linha com erro (opcional)
  disabled?: boolean;         // Estado desabilitado
  placeholder?: string;       // Texto placeholder
}
```

### 8.4. Integração com Compilador

O editor se integra com os hooks de compilação (`useCompiler`, `useLexicalAnalysis`, `useSyntacticAnalysis`) para:
- Validar código em tempo real
- Exibir erros visualmente
- Destacar linhas problemáticas
- Mostrar mensagens de erro contextuais

---

## 9. Regras de Feedback em Tempo Real

A IDE implementa um sistema de validação e feedback em tempo real que fornece informações imediatas ao terapeuta durante a escrita do código.

### 9.1. Estratégias de Validação

#### Validação "Ao Digitar" (Debounced)
- **Trigger**: Após 500ms de inatividade do usuário
- **Escopo**: Análise léxica apenas
- **Objetivo**: Detectar erros básicos rapidamente sem sobrecarregar o servidor
- **Feedback**: Destaque visual de erros léxicos (strings não fechadas, caracteres inválidos)

#### Validação "Ao Salvar"
- **Trigger**: Quando usuário clica em "Salvar" ou "Compilar"
- **Escopo**: Pipeline completo (léxico → sintático → semântico)
- **Objetivo**: Validação completa antes de persistir código
- **Feedback**: Lista completa de erros com linha, tipo e mensagem descritiva

#### Validação "Ao Compilar"
- **Trigger**: Quando usuário solicita compilação para JavaScript
- **Escopo**: Pipeline completo + geração de código
- **Objetivo**: Garantir código executável válido
- **Feedback**: Código JavaScript gerado ou lista de erros bloqueantes

### 9.2. Tipos de Feedback

#### Feedback de Erro
- **Cor**: Vermelho (`bg-red-500/20`)
- **Localização**: Linha específica destacada
- **Mensagem**: Exibida em painel de feedback abaixo do editor
- **Formato**: `[Linha N] Tipo de erro: descrição`

**Exemplos:**
- `[Linha 3] Erro léxico: String não terminada`
- `[Linha 5] Erro sintático: Esperado DELIMITADOR_FECHA_BLOCO`
- `[Linha 2] Erro semântico: Variável 'x' não foi declarada`

#### Feedback de Sucesso
- **Cor**: Verde (`text-green-500`)
- **Localização**: Painel de feedback
- **Mensagem**: Confirmação de validação bem-sucedida
- **Ações**: Botão para visualizar código JavaScript gerado

#### Feedback de Aviso
- **Cor**: Amarelo (`text-yellow-500`)
- **Localização**: Painel de feedback
- **Mensagem**: Avisos não-bloqueantes
- **Exemplo**: "Variável 'x' declarada mas não utilizada"

### 9.3. Regras de Exibição

1. **Prioridade de Erros**: Erros são exibidos na ordem de ocorrência (linha)
2. **Limite de Exibição**: Máximo de 10 erros exibidos simultaneamente
3. **Scroll Automático**: Editor rola automaticamente para primeira linha com erro
4. **Persistência**: Erros permanecem visíveis até correção ou nova validação
5. **Limpeza**: Feedback é limpo quando código é modificado significativamente

### 9.4. Performance

- **Debounce**: Validação ao digitar usa debounce de 500ms
- **Cache**: Resultados de validação são cacheados por React Query
- **Otimização**: Apenas código modificado é revalidado
- **Limite de Requisições**: Máximo de 1 requisição por segundo por usuário

---

## 10. Padrões de UX Aplicados

A IDE RehabSense foi projetada seguindo princípios de UX focados em acessibilidade e usabilidade para profissionais de saúde sem background técnico.

### 10.1. Princípios de Design

#### Simplicidade
- Interface limpa e despoluída
- Apenas funcionalidades essenciais visíveis
- Navegação intuitiva com máximo de 3 níveis de profundidade

#### Feedback Imediato
- Validação em tempo real
- Mensagens de erro claras e acionáveis
- Confirmações visuais para ações importantes

#### Consistência
- Padrões visuais consistentes em toda aplicação
- Componentes reutilizáveis (Design System)
- Linguagem uniforme (português brasileiro)

#### Acessibilidade
- Contraste adequado para leitura
- Tamanhos de fonte legíveis
- Navegação por teclado suportada
- Suporte a leitores de tela (ARIA labels)

### 10.2. Padrões de Navegação

#### Estrutura Hierárquica
```
Dashboard (Home)
├── Pacientes
│   ├── Listar
│   ├── Criar
│   └── Editar
├── Atividades
│   ├── Listar
│   ├── Criar (Manual)
│   ├── Criar (com IA)
│   └── Executar
└── Dispositivos
    ├── Conectar
    └── Detalhes
```

#### Navegação Lateral (Sidebar)
- Sempre visível para acesso rápido
- Ícones + texto para clareza
- Estado ativo destacado visualmente
- Agrupamento lógico de funcionalidades

### 10.3. Padrões de Formulários

#### Validação Progressiva
- Validação em tempo real conforme usuário preenche
- Mensagens de erro contextuais abaixo do campo
- Indicadores visuais (✓ verde para válido, ✗ vermelho para inválido)

#### Agrupamento Lógico
- Campos relacionados agrupados visualmente
- Labels descritivos e claros
- Placeholders com exemplos quando apropriado

### 10.4. Padrões de Feedback Visual

#### Estados de Componentes
- **Normal**: Estado padrão
- **Hover**: Destaque ao passar mouse
- **Active**: Estado de clique/pressão
- **Disabled**: Estado desabilitado (opacidade reduzida)
- **Error**: Estado de erro (borda vermelha)

#### Cores Semânticas
- **Verde**: Sucesso, confirmação
- **Vermelho**: Erro, alerta crítico
- **Amarelo**: Aviso, atenção necessária
- **Azul**: Informação, ações primárias

### 10.5. Padrões de Modais e Diálogos

#### Confirmação de Ações Destrutivas
- Modal de confirmação para deletar recursos
- Botões claros: "Cancelar" (secundário) e "Confirmar" (primário/destrutivo)
- Mensagem explicativa do que será deletado

#### Modais Informativos
- Fechamento por botão X ou clique fora
- Botão de ação primária sempre visível
- Scroll interno quando conteúdo é longo

---

## 11. Telas Principais

A IDE RehabSense possui telas especializadas para cada funcionalidade principal do sistema.

### 11.1. Dashboard (Home)

**Rota:** `/`  
**Descrição:** Tela inicial com visão geral do sistema e métricas principais.

**Funcionalidades:**
- Estatísticas gerais (total de pacientes, atividades, sessões)
- Gráficos de progresso dos pacientes
- Atividades recentes
- Próximas sessões agendadas

**Componentes Principais:**
- Cards de métricas (ActivitiesChart, SessionsChart)
- Gráficos de linha e barra (Recharts)
- Lista de atividades recentes
- Links rápidos para ações principais

---

### 11.2. Gestão de Pacientes

#### Listagem de Pacientes

**Rota:** `/patients`  
**Descrição:** Lista todos os pacientes cadastrados com opções de filtro e busca.

**Funcionalidades:**
- Listagem paginada de pacientes
- Busca por nome ou ID
- Filtros por status, idade, diagnóstico
- Ações: Visualizar, Editar, Deletar
- Botão "Novo Paciente"

**Campos Exibidos:**
- Nome completo
- Idade
- Diagnóstico principal
- Data de cadastro
- Status (Ativo/Inativo)
- Número de atividades realizadas

#### Criação de Paciente

**Rota:** `/patients/create`  
**Descrição:** Formulário para cadastro de novo paciente.

**Campos Obrigatórios:**
- Nome completo
- Data de nascimento
- Sexo
- Diagnóstico principal

**Campos Opcionais:**
- Telefone
- Email
- Endereço
- Observações clínicas
- Histórico médico

**Validação:**
- Nome: mínimo 3 caracteres
- Data de nascimento: formato válido, não futura
- Email: formato válido (se preenchido)

#### Edição de Paciente

**Rota:** `/patients/[id]/edit`  
**Descrição:** Formulário pré-preenchido para edição de paciente existente.

**Funcionalidades:**
- Carregamento automático de dados existentes
- Validação igual à criação
- Histórico de atividades do paciente
- Botão "Salvar Alterações"

---

### 11.3. Gestão de Atividades

#### Listagem de Atividades

**Rota:** `/activities`  
**Descrição:** Lista todas as atividades terapêuticas criadas.

**Funcionalidades:**
- Listagem paginada
- Filtro por tipo, paciente, status
- Busca por nome
- Visualização de código fonte
- Execução de atividade
- Criação rápida (Manual ou com IA)

**Informações Exibidas:**
- Nome da atividade
- Paciente associado
- Data de criação
- Status (Rascunho/Ativa/Concluída)
- Número de execuções
- Última execução

#### Criação Manual de Atividade

**Rota:** `/activities/create`  
**Descrição:** Interface para criação de atividade escrevendo código Physio Lang manualmente.

**Componentes:**
- Editor de código (CodeEditor)
- Painel de feedback de erros
- Formulário de metadados (nome, descrição, paciente)
- Botões: "Validar", "Salvar", "Compilar"
- Modal de código JavaScript gerado

**Fluxo:**
1. Usuário digita código no editor
2. Sistema valida em tempo real (debounced)
3. Usuário preenche metadados
4. Usuário clica "Salvar"
5. Sistema valida completamente
6. Se válido, salva no banco de dados

#### Criação com IA (Vibe Coding)

**Rota:** `/activities/chat`  
**Descrição:** Interface conversacional para criação de atividades usando assistente de IA.

**Componentes:**
- Chat interface (mensagens do usuário e IA)
- Campo de entrada de texto
- Histórico de conversa
- Botão "Gerar Código"
- Preview do código gerado

**Fluxo:**
1. Usuário descreve atividade em português
2. IA faz perguntas para coletar detalhes
3. IA apresenta resumo para confirmação
4. Usuário confirma
5. IA gera código Physio Lang
6. Código é validado automaticamente
7. Se válido, código é inserido no editor
8. Usuário pode editar e salvar

#### Execução de Atividade

**Rota:** `/activities/[id]/waiting`  
**Descrição:** Tela de espera durante execução de atividade.

**Funcionalidades:**
- Contador de tempo decorrido
- Instruções passo a passo
- Feedback visual de progresso
- Dados de sensores em tempo real (se hardware conectado)
- Botão "Cancelar Execução"

**Rota:** `/activities/[id]/result`  
**Descrição:** Tela de resultados após execução.

**Funcionalidades:**
- Resumo da execução
- Gráficos de desempenho
- Dados coletados dos sensores
- Comparação com execuções anteriores
- Botão "Nova Execução"

---

### 11.4. Autenticação

#### Login

**Rota:** `/login`  
**Descrição:** Tela de autenticação de usuários.

**Campos:**
- Username ou Email
- Senha
- Checkbox "Lembrar-me"

**Validação:**
- Campos obrigatórios
- Mensagem de erro em caso de credenciais inválidas
- Redirecionamento automático após login bem-sucedido

#### Registro

**Rota:** `/register`  
**Descrição:** Tela de cadastro de novos usuários (terapeutas).

**Campos:**
- Nome completo
- Email
- Username
- Senha
- Confirmação de senha
- Código de registro (se aplicável)

**Validação:**
- Email válido e único
- Senha: mínimo 8 caracteres
- Confirmação de senha deve coincidir
- Username único

---

### 11.5. Dispositivos

#### Conectar Dispositivo

**Rota:** `/devices/connect`  
**Descrição:** Interface para conexão com luva sensorial via Bluetooth.

**Funcionalidades:**
- Busca de dispositivos BLE disponíveis
- Lista de dispositivos encontrados
- Botão "Conectar" para cada dispositivo
- Indicador de status de conexão
- Botão "Desconectar"

#### Detalhes do Dispositivo

**Rota:** `/devices/details`  
**Descrição:** Informações sobre dispositivo conectado.

**Funcionalidades:**
- Nome e ID do dispositivo
- Status de conexão
- Nível de bateria
- Calibração de sensores
- Teste de sensores individuais
- Histórico de conexões

---

## 12. Estrutura de Testes

A IDE possui uma estrutura de testes organizada para garantir qualidade e confiabilidade do sistema.

### 12.1. Testes do Frontend

#### Localização
- **Unitários**: `src/ide/frontend/__tests__/` (planejado)
- **Integração**: `src/ide/frontend/__tests__/integration/` (planejado)
- **E2E**: `src/ide/frontend/__tests__/e2e/` (planejado)

#### Ferramentas Planejadas
- **Jest/Vitest**: Framework de testes unitários
- **React Testing Library**: Testes de componentes
- **Playwright/Cypress**: Testes end-to-end

#### Categorias de Testes

**Testes de Componentes:**
- Renderização correta
- Interações do usuário
- Estados e props
- Acessibilidade básica

**Testes de Hooks:**
- Lógica de compilação
- Gerenciamento de estado
- Chamadas de API
- Tratamento de erros

**Testes de Integração:**
- Fluxo completo de criação de atividade
- Integração editor → compilador → backend
- Integração com IA (Vibe Coding)
- Persistência de dados

### 12.2. Testes do Backend

#### Localização
- **Unitários**: `src/ide/backend/tests/unit/` (planejado)
- **Integração**: `src/ide/backend/tests/integration/` (planejado)
- **API**: `src/ide/backend/tests/api/` (planejado)

#### Ferramentas Planejadas
- **Pytest**: Framework de testes Python
- **FastAPI TestClient**: Testes de endpoints
- **SQLAlchemy**: Testes de modelos e CRUD

#### Categorias de Testes

**Testes de Endpoints:**
- Validação de entrada
- Respostas corretas
- Códigos de status HTTP
- Tratamento de erros

**Testes de Serviços:**
- Integração com compilador
- Geração de código Physio Lang
- Integração com IA
- Lógica de negócio

**Testes de Banco de Dados:**
- Operações CRUD
- Relacionamentos entre entidades
- Migrações de schema
- Integridade de dados

### 12.3. Testes de Funcionalidade da Interface

#### Cenários de Teste Principais

**Criação de Atividade Manual:**
1. Usuário acessa `/activities/create`
2. Digita código válido no editor
3. Verifica feedback de validação positiva
4. Preenche metadados
5. Salva atividade
6. Verifica persistência no banco

**Criação de Atividade com IA:**
1. Usuário acessa `/activities/chat`
2. Descreve atividade em português
3. Responde perguntas da IA
4. Confirma parâmetros
5. Verifica geração de código
6. Valida código gerado
7. Salva atividade

**Validação de Código:**
1. Usuário digita código com erro
2. Verifica destaque de linha de erro
3. Verifica mensagem de erro exibida
4. Corrige erro
5. Verifica remoção de feedback de erro

**Execução de Atividade:**
1. Usuário seleciona atividade
2. Inicia execução
3. Verifica tela de espera
4. Verifica feedback de progresso
5. Completa execução
6. Verifica tela de resultados

### 12.4. Testes de Regressão

**Checklist de Regressão:**
- [ ] Login e autenticação funcionam corretamente
- [ ] CRUD de pacientes completo
- [ ] CRUD de atividades completo
- [ ] Compilação de código válido
- [ ] Detecção de erros léxicos
- [ ] Detecção de erros sintáticos
- [ ] Detecção de erros semânticos
- [ ] Geração de código JavaScript
- [ ] Integração com IA (Vibe Coding)
- [ ] Conexão com dispositivo BLE
- [ ] Persistência de dados

### 12.5. Testes de Performance

**Métricas Monitoradas:**
- Tempo de resposta da API (< 500ms)
- Tempo de compilação (< 2s para código médio)
- Tempo de carregamento de páginas (< 3s)
- Uso de memória do editor
- Performance de scroll no editor

---

## 13. Setup para Desenvolvimento

### Pré-requisitos
*   Docker e Docker Compose.
*   Node.js v18+.
*   Python 3.10+.

### Passos para Execução

1.  **Backend e Banco de Dados**:
    Navegue até `src/ide/backend`:
    ```bash
    # Copie as variáveis de ambiente exemplo
    cp .env.example .env
    
    # Suba os containers (API + Postgres)
    docker-compose up -d --build
    ```
    A API estará disponível em `http://localhost:8000`. A documentação Swagger pode ser acessada em `/docs`.

2.  **Frontend**:
    Navegue até `src/ide/frontend`:
    ```bash
    # Instale as dependências
    npm install
    
    # Inicie o servidor de desenvolvimento
    npm run dev
    ```
    A aplicação estará acessível em `http://localhost:3000`.

### Variáveis de Ambiente Importantes
*   `DATABASE_URL`: String de conexão com o PostgreSQL.
*   `OPENAI_API_KEY`: Chave para funcionamento do Vibe Coding.
*   `SECRET_KEY`: Chave para assinatura dos tokens JWT.

---

## 14. Roadmap / Pendências

### Funcionalidades Planejadas
*   **Execução Simulado Visual**: Criar um "simulador de luva" visual no frontend que responda ao código JavaScript gerado, permitindo testes sem o hardware físico.
*   **Versionamento de Atividades**: Permitir histórico de versões dos códigos dos exercícios.
*   **Dashboard Avançado**: Métricas mais detalhadas com análise de tendência de recuperação do paciente baseada em IA.

### Dívidas Técnicas
*   **Cobertura de Testes**: Aumentar a cobertura de testes unitários no Frontend (Jest/Vitest) e testes de integração no Backend (Pytest).
*   **Otimização do Editor**: Implementar um *Language Server Protocol (LSP)* completo para a Physio Lang para oferecer autocompletar e linting mais avançado diretamente no editor.