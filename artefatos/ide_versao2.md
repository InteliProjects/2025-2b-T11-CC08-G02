# RehabSense IDE — Documentação da Versão 2

> IDE programável para avaliação e treino de padrões de preensão manual, com frontend Next.js, backend FastAPI e banco de dados PostgreSQL. Este documento descreve arquitetura, setup, rotas, fluxo de uso e pontos de integração do código.

## Sumário
- [Visão Geral da Arquitetura](#visão-geral-da-arquitetura)
- [Guia de Execução](#guia-de-execução)
- [Variáveis de Ambiente](#variáveis-de-ambiente)
- [Estrutura de Pastas](#estrutura-de-pastas)
- [Fluxo da IDE (telas + como usar)](#fluxo-da-ide-telas--como-usar)
- [Mapeamento de Rotas do App](#mapeamento-de-rotas-do-app)
    - [Endpoints Principais da API](#endpoints-principais-da-api)
- [Schemas e Validações de Formulários](#schemas-e-validações-de-formulários)
- [Próximos Passos](#próximos-passos)

## Visão Geral da Arquitetura

- Frontend: Next.js (App Router), TypeScript, Tailwind, React Hook Form + Zod.
- Backend: FastAPI, SQLAlchemy, JWT, Postgres. Serviço público extra para Análise Léxica de código Phy.
- Integração: o frontend gera e valida código Phy (cliente → `/api/lexer/analyze`). Persistências de Pacientes/Atividades/Resultados estão prontas no backend e podem ser integradas futuramente (frontend atualmente usa mocks para dados de lista).

## Guia de Execução

### Backend
1. Entrar na pasta: `src/ide/backend`
2. Duplicar env: `cp .env.example .env`
3. Subir serviços: `docker-compose up -d`
4. Acessos:
   - API: http://localhost:8000
   - Docs (Swagger): http://localhost:8000/docs
   - PgAdmin: http://localhost:5050

Credenciais padrão (seed):
- Terapeuta admin: `admin / admin123` (role = 1)
- PgAdmin: `admin@rehabsense.com / admin123`

### Frontend
1. Entrar em `src/ide/frontend`
2. Instalar deps: `npm install`
3. Rodar dev: `npm run dev`
4. App: http://localhost:3000

Config da URL da API (frontend): defina `NEXT_PUBLIC_API_URL` apontando para o backend (ex.: `http://localhost:8000`).

### Como rodar no GitHub Codespaces

Este repositório está configurado para rodar no GitHub Codespaces.

1. Clique no botão **Code** no repositório do GitHub.
2. Selecione a aba **Codespaces**.
3. Clique em **Create codespace on main**.

O ambiente será configurado automaticamente com todas as dependências necessárias.

#### Iniciando a Aplicação no Codespaces

Após o Codespace carregar:

**Backend:**
Abra um terminal e execute:
```bash
cd src/ide/backend
docker-compose up --build
```

**Frontend:**
Abra um novo terminal e execute:
```bash
cd src/ide/frontend
npm run dev
```

O frontend estará acessível na porta 3000 e o backend na porta 8000. O sistema detectará automaticamente que está rodando no Codespaces e ajustará as URLs da API.

## Variáveis de Ambiente

### Backend (`src/ide/backend/.env`)
- `DATABASE_URL`: URL Postgres (docker-compose já fornece `postgresql://rehabsense:rehabsense123@db:5432/rehabsense_db`).
- `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`.
- `PROJECT_NAME`, `VERSION`, `DEBUG`.
- `SECRET_KEY`: gere uma chave segura (>= 32 chars). Exemplo: `python -c 'import secrets; print(secrets.token_urlsafe(32))'`.
- `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES` (JWT).
- `OPENAI_API_KEY`: obtenha uma chave de API por meio da [plataforma oficial da Open AI](https://platform.openai.com/api-keys) (https://platform.openai.com/api-keys)
- `PGADMIN_EMAIL`, `PGADMIN_PASSWORD` (opcional).

### Frontend
- `NEXT_PUBLIC_API_URL`: base da API (ex.: `http://localhost:8000`).

## Estrutura de Pastas

```
src/ide/
├── backend/
│   ├── alembic/              # Migrações de banco (e.g., add_chat_tables.py)
│   ├── app/
│   │   ├── api/endpoints/    # auth, users, patients, activities, results, lexer, chat
│   │   ├── core/             # deps (auth), security (JWT)
│   │   ├── crud/             # Operações (base, user, patient, activity, result, chat)
│   │   ├── models/           # SQLAlchemy models (user, patient, activity, result, chat)
│   │   ├── schemas/          # Pydantic (user, patient, activity, result, lexer, chat)
│   │   └── services/         # lexer.py, activity_generator.py, agents.py
│   ├── config/               # settings.py, database.py
│   ├── main.py               # FastAPI app
│   ├── docker-compose.yml    # Postgres + API + PgAdmin
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
└── frontend/
    ├── app/                  # Rotas Next.js (login, register, patients, activities, chat)
    ├── components/           # Componentes UI, layout, charts
    ├── hooks/                # Lógicas de tela (forms, listas, lexer, chat, register)
    ├── lib/                  # phy-code-generator.ts, react-query.ts, utils.ts
    ├── services/api.ts       # Client Axios
    ├── constants/            # labels, routes, enums, api
    ├── types/                # Definições de tipos (patient, activity, chat, lexer, etc.)
    ├── utils/                # Funções utilitárias (auth, dates, strings)
    ├── package.json
    ├── next.config.ts
    ├── tsconfig.json
    └── README.md
```

Assets/Screenshots da IDE: `assets/ide/*.png` (usados adiante).

### Backend (`src/ide/backend/`)

- App principal: `main.py` (CORS, roteador em `/api`).
- Banco/ORM: `config/database.py` (models em `app/models/*`, incluindo `chat.py`).
- Segurança: `app/core/security.py` (JWT), `app/core/deps.py` (dependências de auth).
- Rotas agregadas: `app/api/api.py`.
- Endpoints de negócio: `app/api/endpoints/{auth,users,patients,activities,results}.py`.
- Serviços:
    - Análise léxica: `app/api/endpoints/lexer.py` → `app/services/lexer.py`.
    - Geração de atividades (IA): `app/services/activity_generator.py`.
    - Agentes/Chat (IA): `app/services/agents.py`.

### Frontend (`src/ide/frontend/`)

- Client HTTP: `services/api.ts` (usa `NEXT_PUBLIC_API_URL`).
- Rotas (constantes): `constants/routes.ts`.
- Geração de código Phy: `lib/phy-code-generator.ts`.
- Hooks principais:
  - `useLoginForm` / `useRegisterForm` — autenticação e navegação (integrado com a API).
  - `usePatientsList` / `useActivitiesList` — listagens (integrado com a API).
  - `usePatientCreateForm` / `usePatientEditForm` — CRUD de pacientes.
  - `useActivityCreateForm` — constrói passos da atividade, gera/edita código, valida via lexer.
  - `useLexicalAnalysis` — integra com `/api/lexer/analyze` (React Query).
  - `useActivityResult` — exibe resultado (integrado com a API).
  - `useChatAssistant` — integra com endpoints de chat (`api/chat/*`)

## Fluxo da IDE (telas + como usar)

1) Login (Integrado com a API)

![Login](../assets/ide/login.png)

- A tela de login salva um token simulado em `localStorage` e redireciona para Atividades.

2) Lista de Pacientes

![Pacientes](../assets/ide/pacientes.png)

- Pesquisa por nome/clínica, ações de edição/remoção (mock). Botão “Novo Paciente”.

3) Cadastro de Paciente

![Criar Paciente](../assets/ide/criar_pacientes.png)

- Formulário validado com React Hook Form + Zod. Campos pessoais e clínicos.

4) Lista de Atividades (Integrado com a API)

![Atividades](../assets/ide/atividades_atualizado.png)

- Pesquisa, status com chips, ação “COMEÇAR” para atividades pendentes, botão “Nova Atividade”.

5) Criar Atividade (montagem de passos + editor de código)

![Validação OK](../assets/ide/validacao_codigo_verdadeiro.png)

- Adicione passos do tipo “grip”, “hold” e “release”.
- O código Phy é gerado automaticamente e pode ser editado manualmente.
- “Validar Código” chama o analisador léxico do backend; exibe tokens ou erro.
- Essa tela também pode ser usada para edição de uma atividade já criada.

![Validação com Erro](../assets/ide/validacao_codigo_falso.png)

6) Execução (modo de espera)

![Aguardando Execução](../assets/ide/realizando_tarefas.png)

- Tela de “Aguardando conclusão” simula a execução no dispositivo IoT e redireciona para Resultado.

7) Resultado da Atividade

![Resultado](../assets/ide/resultado_atividade.png)

- Resumo por passo (sucesso/parcial/falha), métricas (força média, duração) e gráficos.

8) Visualização da Árvore Sintática Abstrata (AST) da Atividade

- Ferramenta de análise léxica visual que permite ao desenvolvedor ou terapeuta inspecionar como o código Phy é interpretado estruturalmente pelo sistema.

![AST](../assets/ide/ast1.png)

- É possível visualizar a Árvore Sintática Abstrata (AST). Esta visualização decompõe o código em nós hierárquicos, facilitando o entendimento da lógica de execução.

![Validação AST OK](../assets/ide/ast2.png)

- Quando o código inserido está gramaticalmente correto segundo a especificação da linguagem Phy, a árvore é renderizada completamente com indicadores visuais de sucesso (verde), confirmando que a atividade está pronta para ser salva.

![Validação AST com Erro](../assets/ide/ast3.png)

- Caso o código contenha erros de sintaxe ou comandos inválidos, a geração da árvore é interrompida. O sistema destaca visualmente o ponto de falha (em vermelho) e fornece feedback sobre o erro léxico encontrado, agilizando a correção.

9) Criar Atividade com IA

- O módulo de Chat (Assistente) que permite ao terapeuta gerar códigos de atividades complexas utilizando apenas linguagem natural, sem necessidade de conhecer a sintaxe Phy profundamente.

![Criação de Atividade com IA - Parte 1](../assets/ide/criar_com_ia1.png)

- Navegue até a aba "Chat" ou "Nova com IA" para iniciar uma sessão com o assistente inteligente.

![Criação de Atividade com IA - Parte 2](../assets/ide/criar_com_ia2.png)

- Digite no chat os requisitos da terapia, por exemplo: "Crie uma atividade de pinça com 5 repetições, segurando por 3 segundos". O assistente interpreta a intenção clínica.

![Criação de Atividade com IA - Parte 3](../assets/ide/criar_com_ia3.png)

- A IA processa o pedido e retorna o código Phy estruturado e validado, pronto para uso.

![Criação de Atividade com IA - Parte 4](../assets/ide/criar_com_ia4.png)

- O código gerado é apresentado no editor, permitindo revisão, teste imediato ou salvamento na biblioteca de atividades.

10) Resultado da Atividade Gerada com IA

![Resultado_IA](../assets/ide/atividade_ia.png)

- Resumo da atividade criada com o auxílio do agente de IA.

## Mapeamento de Rotas do App

Fonte: `src/ide/frontend/constants/routes.ts`.

```ts
export const ROUTES = {
  HOME: '/',
  LOGIN: '/login',
  REGISTER: '/register',
  PATIENTS: '/patients',
  PATIENTS_CREATE: '/patients/create',
  PATIENT_EDIT: (id: number) => `/patients/${id}/edit`,
  ACTIVITIES: '/activities',
  ACTIVITIES_CREATE: '/activities/create',
  ACTIVITY_WAITING: (id: number) => `/activities/${id}/waiting`,
  ACTIVITY_RESULT: (id: number) => `/activities/${id}/result`,
  RESULTS: '/results',
  IDE: '/ide',
} as const;
```

### Endpoints Principais da API

Prefixo: `/api` (ver agregador em `src/ide/backend/app/api/api.py`).

- Autenticação (público):
  - `POST /auth/register`
  - `POST /auth/login` → retorna `{ access_token, token_type }`
- Usuários (JWT): `GET /users/me`, CRUD em `/users/*` (apenas terapeuta para listagem/alteração de outros).
- Pacientes (JWT): CRUD em `/patients/*`.
- Atividades (JWT): CRUD e filtros em `/activities/*`.
- Resultados (JWT): CRUD e filtros em `/results/*`.
- Analisador Léxico (público):
  - `POST /lexer/analyze` → tokens ou erro léxico (200 sempre)
  - `GET  /lexer/health` → status do serviço

Modelos de request/response: `src/ide/backend/app/schemas/*.py`.

## Schemas e Validações de Formulários

### Criar Atividade — Zod
Arquivo: `src/ide/frontend/app/activities/create/schema/activity.schema.ts`.

- `steps` é uma união discriminada por `type` com três variações:
  - `grip`: `{ gripType: 'pinch' | 'power' | 'lateral' | 'palmar' | 'tripod' | 'pulp' }`
  - `hold`: `{ duration: number (1..60) }`
  - `release`: sem campos adicionais

Erros e mensagens são tratados pelo React Hook Form.

### Login/Registro/Paciente
- Schemas em `src/ide/frontend/app/*/schema/*.schema.ts`.
- Hooks de formulário correspondentes em `src/ide/frontend/hooks/*`.

## Próximos Passos

- Expandir o serviço de análise (`lexer.py`) integrando os módulos sintático e semântico (validação de tipos e escopo).
- Implementar a geração de código intermediário (AST anotada ou TAC) e expor via endpoints da API.
- Atualizar o editor de código no frontend para exibir erros semânticos com mensagens claras e referência de linha.
- Executar o protocolo de testes de usabilidade com no mínimo 3 profissionais de saúde (Fisioterapeutas/TOs).
- Priorizar e aplicar as correções críticas de UX/UI e acessibilidade levantadas nos testes práticos.
