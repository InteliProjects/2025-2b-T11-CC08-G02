'use client';

type AuthData = {
  token: string;
  tokenType: 'bearer';
  user: {
    id: number;
    username: string;
    role: number;
  };
  expiresAt: number;
};

const STORAGE_KEY = 'rehabsense_auth';

export const saveAuth = (token: string, user: AuthData['user']) => {
  if (typeof window === 'undefined') return;
  const data: AuthData = {
    token,
    tokenType: 'bearer',
    user,
    expiresAt: Date.now() + 12 * 60 * 60 * 1000,
  };
  localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
};

export const getAuth = (): AuthData | null => {
  if (typeof window === 'undefined') return null;
  const raw = localStorage.getItem(STORAGE_KEY);
  if (!raw) return null;
  try {
    const data = JSON.parse(raw) as AuthData;
    if (Date.now() > data.expiresAt) {
      logout();
      return null;
    }
    return data;
  } catch {
    return null;
  }
};

export const getToken = (): string | null => getAuth()?.token ?? null;
export const getCurrentUser = (): AuthData['user'] | null => getAuth()?.user ?? null;
export const isAuthenticated = (): boolean => !!getToken();

export const logout = () => {
  if (typeof window === 'undefined') return;
  localStorage.removeItem(STORAGE_KEY);
  window.location.href = '/login';
};

/**
 * Retorna headers de autenticação para requisições HTTP.
 * Inclui o token JWT no formato Bearer se o usuário estiver autenticado.
 */
export const getAuthHeaders = (): HeadersInit => {
  const token = getToken();
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
  };
  
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }
  
  return headers;
};

