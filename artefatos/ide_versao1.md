# RehabSense IDE — Documentação da Versão 1

> IDE programável para avaliação e treino de padrões de preensão manual, com backend FastAPI e frontend Next.js. Este documento descreve arquitetura, setup, rotas, fluxo de uso e pontos de integração do código.

---

## Sumário
- Visão Geral e Arquitetura
- Como Rodar (dev)
- Variáveis de Ambiente
- Estrutura de Pastas
- Backend (FastAPI + Postgres)
- Frontend (Next.js/React)
- Fluxo da IDE (telas + como usar)
- Geração e Validação de Código Phy
- Mapeamento de Rotas do App
- Schemas e Validações de Formulários
- Endpoints Principais da API
- Próximos Passos

---

## Visão Geral e Arquitetura

- Frontend: Next.js (App Router), TypeScript, Tailwind, React Hook Form + Zod.
- Backend: FastAPI, SQLAlchemy, JWT, Postgres. Serviço público extra para Análise Léxica de código Phy.
- Integração: o frontend gera e valida código Phy (cliente → `/api/lexer/analyze`). Persistências de Pacientes/Atividades/Resultados estão prontas no backend e podem ser integradas futuramente (frontend atualmente usa mocks para dados de lista).

---

## Como Rodar (dev)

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

---

## Variáveis de Ambiente

### Backend (`src/ide/backend/.env`)
- `DATABASE_URL`: URL Postgres (docker-compose já fornece `postgresql://rehabsense:rehabsense123@db:5432/rehabsense_db`).
- `PROJECT_NAME`, `VERSION`, `DEBUG`.
- `SECRET_KEY`: gere uma chave segura (>= 32 chars). Exemplo: `python -c 'import secrets; print(secrets.token_urlsafe(32))'`.
- `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES` (JWT).
- `PGADMIN_EMAIL`, `PGADMIN_PASSWORD` (opcional).

### Frontend
- `NEXT_PUBLIC_API_URL`: base da API (ex.: `http://localhost:8000`).

---

## Estrutura de Pastas

```
src/ide/
├── backend/
│   ├── app/
│   │   ├── api/endpoints/        # auth, users, patients, activities, results, lexer
│   │   ├── core/                 # deps (auth), security (JWT)
│   │   ├── crud/                 # operações de banco
│   │   ├── models/               # SQLAlchemy models
│   │   ├── schemas/              # Pydantic (request/response)
│   │   └── services/lexer.py     # analisador léxico Phy
│   ├── config/                   # settings.py, database.py
│   ├── main.py                   # FastAPI app
│   ├── docker-compose.yml        # Postgres + API + PgAdmin
│   └── README.md
└── frontend/
    ├── app/                      # rotas Next.js (login, patients, activities)
    ├── hooks/                    # lógicas de tela (forms, listas, lexer)
    ├── lib/phy-code-generator.ts # geração/validação de config → Phy
    ├── services/api.ts           # client Axios (lexer)
    ├── constants/                # labels, routes, enums
    └── README.md
```

Assets/Screenshots da IDE: `assets/ide/*.png` (usados adiante).

---

## Backend (FastAPI + Postgres)

- App principal: `src/ide/backend/main.py` (CORS liberado em dev, roteador em `/api`).
- Banco/ORM: `config/database.py` (engine, SessionLocal, Base), models em `app/models/*`.
- Segurança: `app/core/security.py` (JWT), `app/core/deps.py` (dependências de auth).
- Rotas agregadas: `app/api/api.py`.
- Endpoints de negócio: `app/api/endpoints/{auth,users,patients,activities,results}.py`.
- Serviço de análise léxica (público): `app/api/endpoints/lexer.py` → `app/services/lexer.py`.

---

## Frontend (Next.js/React)

- Client HTTP: `src/ide/frontend/services/api.ts` (usa `NEXT_PUBLIC_API_URL`).
- Rotas (constantes): `src/ide/frontend/constants/routes.ts`.
- Geração de código Phy: `src/ide/frontend/lib/phy-code-generator.ts`.
- Hooks principais:
  - `useLoginForm` — autenticação mock e navegação.
  - `usePatientsList` / `useActivitiesList` — listagens com dados mock.
  - `useActivityCreateForm` — constrói passos da atividade, gera/edita código, valida via lexer.
  - `useLexicalAnalysis` — integra com `/api/lexer/analyze` (React Query).
  - `useActivityResult` — exibe resultado (mock).

Observação: esta versão do frontend usa dados mock para pacientes/atividades/resultados. A integração com os endpoints REST do backend está pronta para ser conectada.

---

## Fluxo da IDE (telas + como usar)

1) Login (mock)

![Login](../assets/ide/login.png)

- A tela de login salva um token simulado em `localStorage` e redireciona para Atividades.

2) Lista de Pacientes

![Pacientes](../assets/ide/pacientes.png)

- Pesquisa por nome/clínica, ações de edição/remoção (mock). Botão “Novo Paciente”.

3) Cadastro de Paciente

![Criar Paciente](../assets/ide/criar_pacientes.png)

- Formulário validado com React Hook Form + Zod. Campos pessoais e clínicos.

4) Lista de Atividades

![Atividades](../assets/ide/atividades.png)

- Pesquisa, status com chips, ação “COMEÇAR” para atividades pendentes, botão “Nova Atividade”.

5) Criar Atividade (montagem de passos + editor de código)

![Validação OK](../assets/ide/validacao_codigo_verdadeiro.png)

- Adicione passos do tipo “grip”, “hold” e “release”.
- O código Phy é gerado automaticamente e pode ser editado manualmente.
- “Validar Código” chama o analisador léxico do backend; exibe tokens ou erro.

![Validação com Erro](../assets/ide/validacao_codigo_falso.png)

6) Execução (modo de espera)

![Aguardando Execução](../assets/ide/realizando_tarefas.png)

- Tela de “Aguardando conclusão” simula a execução no dispositivo IoT e redireciona para Resultado.

7) Resultado da Atividade

![Resultado](../assets/ide/resultado_atividade.png)

- Resumo por passo (sucesso/parcial/falha), métricas (força média, duração) e gráficos.

---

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

---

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

---

## Endpoints Principais da API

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

---

## Próximos Passos

- Integrar frontend com CRUD real da API (substituir mocks por chamadas HTTP).
- Persistir atividades com `generated_code` e metadados calculados (ex.: `tokens_count`).
- Proteger rotas no frontend com verificação de autenticação (guard usando `utils/auth.ts`).
- Ajustar CORS e `allow_origins` para ambientes de produção.
- Expandir o analisador léxico para parsing/sintaxe (futuro compilador/interpretador Phy).

---
