# Guia de Integração - Autenticação JWT

Este documento fornece instruções completas para desenvolvedores frontend integrarem o serviço de autenticação da API RehabSense.

## Índice

- [Visão Geral](#visão-geral)
- [Fluxo de Autenticação](#fluxo-de-autenticação)
- [Endpoints](#endpoints)
- [Integração com LocalStorage](#integração-com-localstorage)
- [Exemplos de Código](#exemplos-de-código)
- [Tratamento de Erros](#tratamento-de-erros)
- [Boas Práticas](#boas-práticas)

## Visão Geral

A API utiliza **JWT (JSON Web Tokens)** para autenticação. Todos os endpoints, exceto `/api/auth/register` e `/api/auth/login`, requerem autenticação.

### Roles (Papéis)

- **role = 1**: Terapeuta (acesso completo a todos os recursos)

### Validade do Token

- Tokens expiram após **12 horas** (720 minutos)
- Após a expiração, o usuário deve fazer login novamente

## Fluxo de Autenticação

```
┌─────────────┐
│   Usuário   │
└──────┬──────┘
       │
       │ 1. Faz login
       ▼
┌─────────────────────────────┐
│  POST /api/auth/login       │
│  { username, password }     │
└──────────┬──────────────────┘
           │
           │ 2. Recebe token JWT
           ▼
┌─────────────────────────────┐
│  Armazena no localStorage   │
│  token: "eyJhbGc..."        │
└──────────┬──────────────────┘
           │
           │ 3. Usa token em requisições
           ▼
┌─────────────────────────────┐
│  Header: Authorization      │
│  Bearer eyJhbGc...          │
└─────────────────────────────┘
```

## Endpoints

### 1. Registro de Usuário

**Endpoint:** `POST /api/auth/register`

**Corpo da Requisição:**
```json
{
  "username": "joao_silva",
  "password": "senha123",
  "role": 1
}
```

**Resposta de Sucesso (201):**
```json
{
  "id": 1,
  "username": "joao_silva",
  "role": 1,
  "created_at": "2025-10-28T10:00:00Z"
}
```

**Possíveis Erros:**
- `400`: Username já registrado

### 2. Login

**Endpoint:** `POST /api/auth/login`

**Corpo da Requisição:**
```json
{
  "username": "joao_silva",
  "password": "senha123"
}
```

**Resposta de Sucesso (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Possíveis Erros:**
- `401`: Credenciais incorretas

### 3. Obter Usuário Atual

**Endpoint:** `GET /api/users/me`

**Headers:**
```
Authorization: Bearer <seu_token>
```

**Resposta de Sucesso (200):**
```json
{
  "id": 1,
  "username": "joao_silva",
  "role": 1,
  "created_at": "2025-10-28T10:00:00Z"
}
```

## Integração com LocalStorage

### Estrutura Recomendada

Armazene as seguintes informações no `localStorage`:

```javascript
// Após login bem-sucedido
const authData = {
  token: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  tokenType: "bearer",
  user: {
    id: 1,
    username: "joao_silva",
    role: 1
  }
};

localStorage.setItem('rehabsense_auth', JSON.stringify(authData));
```

### Funções Utilitárias

```javascript
// auth.js - Funções utilitárias para autenticação

/**
 * Salva dados de autenticação no localStorage
 */
export const saveAuth = (token, user) => {
  const authData = {
    token,
    tokenType: "bearer",
    user,
    expiresAt: Date.now() + (12 * 60 * 60 * 1000) // 12 horas
  };
  localStorage.setItem('rehabsense_auth', JSON.stringify(authData));
};

/**
 * Recupera dados de autenticação do localStorage
 */
export const getAuth = () => {
  const authJson = localStorage.getItem('rehabsense_auth');
  if (!authJson) return null;

  const authData = JSON.parse(authJson);

  // Verifica se o token expirou
  if (Date.now() > authData.expiresAt) {
    logout();
    return null;
  }

  return authData;
};

/**
 * Retorna o token JWT
 */
export const getToken = () => {
  const auth = getAuth();
  return auth ? auth.token : null;
};

/**
 * Retorna o usuário atual
 */
export const getCurrentUser = () => {
  const auth = getAuth();
  return auth ? auth.user : null;
};

/**
 * Verifica se o usuário está autenticado
 */
export const isAuthenticated = () => {
  return getToken() !== null;
};

/**
 * Verifica se o usuário é terapeuta
 */
export const isTherapist = () => {
  const user = getCurrentUser();
  return user && user.role === 1;
};

/**
 * Remove autenticação (logout)
 */
export const logout = () => {
  localStorage.removeItem('rehabsense_auth');
  window.location.href = '/login';
};
```

## Exemplos de Código

### Vanilla JavaScript / Fetch API

#### Login

```javascript
async function login(username, password) {
  try {
    const response = await fetch('http://localhost:8000/api/auth/login', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password }),
    });

    if (!response.ok) {
      throw new Error('Credenciais inválidas');
    }

    const data = await response.json();

    // Buscar informações do usuário
    const userResponse = await fetch('http://localhost:8000/api/users/me', {
      headers: {
        'Authorization': `Bearer ${data.access_token}`,
      },
    });

    const user = await userResponse.json();

    // Salvar no localStorage
    saveAuth(data.access_token, user);

    // Redirecionar para dashboard
    window.location.href = '/dashboard';

  } catch (error) {
    console.error('Erro no login:', error);
    alert('Falha no login. Verifique suas credenciais.');
  }
}
```

#### Requisição Autenticada

```javascript
async function fetchActivities() {
  const token = getToken();

  if (!token) {
    window.location.href = '/login';
    return;
  }

  try {
    const response = await fetch('http://localhost:8000/api/activities/', {
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });

    if (response.status === 401) {
      // Token inválido ou expirado
      logout();
      return;
    }

    const data = await response.json();
    return data;

  } catch (error) {
    console.error('Erro ao buscar atividades:', error);
  }
}
```

### Axios

#### Configuração do Axios

```javascript
// api.js - Configuração do cliente Axios

import axios from 'axios';
import { getToken, logout } from './auth';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para adicionar token em todas as requisições
api.interceptors.request.use(
  (config) => {
    const token = getToken();
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Interceptor para tratar erros de autenticação
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      // Token inválido ou expirado
      logout();
    }
    return Promise.reject(error);
  }
);

export default api;
```

#### Uso do Axios

```javascript
import api from './api';
import { saveAuth } from './auth';

// Login
async function login(username, password) {
  try {
    const { data } = await api.post('/auth/login', { username, password });

    // Buscar informações do usuário
    const userResponse = await api.get('/users/me', {
      headers: {
        'Authorization': `Bearer ${data.access_token}`,
      },
    });

    saveAuth(data.access_token, userResponse.data);

    window.location.href = '/dashboard';

  } catch (error) {
    console.error('Erro no login:', error);
    throw error;
  }
}

// Buscar atividades
async function getActivities() {
  try {
    const { data } = await api.get('/activities/');
    return data;
  } catch (error) {
    console.error('Erro ao buscar atividades:', error);
    throw error;
  }
}
```

## Credenciais de Teste

Para testar a API, use as seguintes credenciais:

**Terapeuta Padrão:**
- Username: `admin`
- Password: `admin123`
- Role: `1` (terapeuta)
---

**Desenvolvido pela equipe RehabSense**
