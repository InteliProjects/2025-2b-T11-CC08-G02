# RehabSense Backend API

API REST completa com autenticação JWT para o sistema RehabSense - Plataforma de reabilitação com dispositivos sensoriais.

## Índice

- [Quick Start](#quick-start)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Autenticação](#autenticação)
- [Análise Léxica](#análise-léxica)
- [Endpoints](#endpoints)
- [Banco de Dados](#banco-de-dados)
- [Desenvolvimento](#desenvolvimento)

## Quick Start

### 1. Iniciar o sistema

```bash
cd src/ide/backend
cp .env.example .env
docker-compose up -d
```

### 2. Acessar a API

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **PgAdmin**: http://localhost:5050

### 3. Credenciais Padrão

**Terapeuta Admin:**
- Username: `admin`
- Password: `admin123`
- Role: `1`

**PgAdmin:**
- Email: `admin@rehabsense.com`
- Password: `admin123`

### 4. Testar Autenticação

**Login:**
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

**Usar Token:**
```bash
curl -X GET "http://localhost:8000/api/users/me" \
  -H "Authorization: Bearer <seu_token>"
```

## Estrutura do Projeto

```
src/ide/backend/
├── app/
│   ├── api/
│   │   ├── endpoints/
│   │   │   ├── auth.py           # Login e registro (público)
│   │   │   ├── users.py          # Gerenciamento de users
│   │   │   ├── patients.py       # Gerenciamento de patients
│   │   │   ├── activities.py     # Atividades terapêuticas
│   │   │   ├── results.py        # Resultados
│   │   │   ├── dashboard.py      # Estatísticas para dashboard
│   │   │   └── lexer.py          # Análise léxica de código Phy
│   │   └── api.py                # Agregador de rotas
│   ├── core/
│   │   ├── deps.py               # Dependencies (auth)
│   │   └── security.py           # JWT e bcrypt
│   ├── crud/
│   │   ├── base.py               # CRUD genérico
│   │   ├── user.py
│   │   ├── patient.py
│   │   ├── activity.py
│   │   └── result.py
│   ├── models/
│   │   ├── user.py               # Tabela users
│   │   ├── patient.py            # Tabela patients
│   │   ├── activity.py
│   │   └── result.py
│   ├── schemas/
│   │   ├── user.py               # + Token schemas
│   │   ├── patient.py
│   │   ├── activity.py
│   │   ├── result.py
│   │   └── lexer.py              # Schemas para análise léxica
│   └── services/
│       └── lexer.py              # Analisador léxico Phy
├── config/
│   ├── database.py
│   └── settings.py
├── main.py                       # FastAPI app
├── seed.py                       # Database seeder
├── docker-compose.yml
├── Dockerfile
├── init.sql                      # Schema inicial
├── requirements.txt
├── README.md                     # Este arquivo
└── AUTH_INTEGRATION.md           # Guia completo de integração
```

## Análise Léxica

### Novo Endpoint: Analisador Léxico da Linguagem Phy

A API inclui suporte para análise léxica de código fonte da linguagem **Phy**, permitindo que o frontend valide código gerado pela IDE antes da execução.

**Endpoint**: `POST /api/lexer/analyze`  
**Autenticação**: Não requerida (público)  
**Documentação completa**: Ver `artefatos/integracao-analisador-lexico.md`

### Exemplo de Uso

**Código válido:**

```bash
curl -X POST "http://localhost:8000/api/lexer/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "nome = \"Roberto\"\nidade = 47\nmostrar(\"Olá!\")",
    "filename": "exercicio.phy"
  }'
```

**Resposta de sucesso:**

```json
{
  "success": true,
  "tokens": [
    {"tipo": "IDENTIFICADOR", "valor": "nome", "linha": 1},
    {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 1},
    {"tipo": "TEXTO", "valor": "Roberto", "linha": 1},
    {"tipo": "IDENTIFICADOR", "valor": "idade", "linha": 2},
    {"tipo": "OPERADOR_ATRIBUICAO", "valor": "=", "linha": 2},
    {"tipo": "NUMERO", "valor": 47, "linha": 2},
    {"tipo": "FUNCAO_MOSTRAR", "valor": "mostrar", "linha": 3},
    {"tipo": "DELIMITADOR_ABRE_PARENTESES", "valor": "(", "linha": 3},
    {"tipo": "TEXTO", "valor": "Olá!", "linha": 3},
    {"tipo": "DELIMITADOR_FECHA_PARENTESES", "valor": ")", "linha": 3}
  ],
  "token_count": 10,
  "filename": "exercicio.phy"
}
```

**Código com erro:**

```bash
curl -X POST "http://localhost:8000/api/lexer/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "texto msg = \"sem fechar",
    "filename": "erro.phy"
  }'
```

**Resposta de erro:**

```json
{
  "success": false,
  "error": "String não terminada na linha 1",
  "error_line": 1,
  "filename": "erro.phy"
}
```