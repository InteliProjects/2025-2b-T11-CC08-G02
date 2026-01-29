import axios, { AxiosInstance } from 'axios';
import {
  LexicalAnalysisRequest,
  LexicalAnalysisResponse,
} from '@/types/lexer';
import {
  SyntacticAnalysisRequest,
  SyntacticAnalysisResponse,
} from '@/types/parser';
import {
  CompileRequest,
  CompileResponse,
} from '@/types/compiler';
import { getToken, logout } from '@/utils/auth';
import {
  Patient,
  PatientList,
  PatientCreate,
  PatientUpdate
} from '@/types/patient';

import { API_URL } from '@/constants/api';

const apiClient: AxiosInstance = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.request.use(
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

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const isAuthRoute =
      error.config.url === '/api/auth/login' ||
      error.config.url === '/api/auth/register';

    if (error.response && error.response.status === 401 && !isAuthRoute) {
      logout();
    }
    return Promise.reject(error);
  }
);

/**
 * Analisa código Phy usando o analisador léxico do backend.
 * * Envia código fonte Phy para o backend e retorna os tokens identificados
 * ou erros léxicos encontrados durante a análise.
 * * @param request - Objeto contendo o código e filename opcional
 * @returns Promise com a resposta da análise léxica
 */
export async function analyzeLexical(
  request: LexicalAnalysisRequest
): Promise<LexicalAnalysisResponse> {
  const response = await apiClient.post<LexicalAnalysisResponse>(
    '/api/lexer/analyze',
    request
  );
  return response.data;
}

/**
 * Verifica se o serviço de análise léxica está funcionando.
 * * @returns Promise com status do serviço
 */
export async function checkLexerHealth(): Promise<{
  status: string;
  service: string;
  version: string;
}> {
  const response = await apiClient.get('/api/lexer/health');
  return response.data;
}

/**
 * Analisa código Phy usando o analisador sintático do backend.
 * 
 * Executa análise completa (léxica + sintática) do código, retornando
 * a árvore sintática abstrata (AST) ou erros encontrados.
 * 
 * @param request - Objeto contendo o código e filename opcional
 * @returns Promise com a resposta da análise sintática
 */
export async function analyzeSyntax(
  request: SyntacticAnalysisRequest
): Promise<SyntacticAnalysisResponse> {
  const response = await apiClient.post<SyntacticAnalysisResponse>(
    '/api/parser/analyze',
    request
  );
  return response.data;
}

/**
 * Verifica se o serviço de análise sintática está funcionando.
 *
 * @returns Promise com status do serviço
 */
export async function checkParserHealth(): Promise<{
  status: string;
  service: string;
  version: string;
}> {
  const response = await apiClient.get('/api/parser/health');
  return response.data;
}

/**
 * Compila código Physio Lang para JavaScript.
 *
 * Executa análise completa (léxica + sintática) e gera código JavaScript
 * executável a partir do código Physio Lang.
 *
 * @param request - Objeto contendo o código fonte
 * @returns Promise com a resposta da compilação
 */
export async function compileCode(
  request: CompileRequest
): Promise<CompileResponse> {
  const response = await apiClient.post<CompileResponse>(
    '/api/compiler/compile',
    request
  );
  return response.data;
}

const PATIENTS_API_URL = '/api/patients';

/**
 * Busca a lista paginada de pacientes.
 * O backend suporta skip/limit.
 */
export async function getPatients(
  skip: number = 0,
  limit: number = 100
): Promise<PatientList> {
  const response = await apiClient.get<PatientList>(PATIENTS_API_URL, {
    params: { skip, limit },
  });
  return response.data;
}

/**
 * Busca um paciente específico pelo ID
 */
export async function getPatientById(patientId: number): Promise<Patient> {
  const response = await apiClient.get<Patient>(
    `${PATIENTS_API_URL}/${patientId}`
  );
  return response.data;
}

/**
 * Deleta um paciente pelo ID.
 * Requer autenticação de terapeuta.
 */
export async function deletePatient(patientId: number): Promise<void> {
  await apiClient.delete(`${PATIENTS_API_URL}/${patientId}`);
}

/**
 * Cria um novo paciente.
 */
export async function createPatient(patientData: PatientCreate): Promise<Patient> {
  const response = await apiClient.post<Patient>(PATIENTS_API_URL, patientData);
  return response.data;
}

/**
 * Atualiza um paciente existente.
 */
export async function updatePatient(
  patientId: number,
  patientData: PatientUpdate
): Promise<Patient> {
  const response = await apiClient.put<Patient>(
    `${PATIENTS_API_URL}/${patientId}`,
    patientData
  );
  return response.data;
}

export default apiClient;