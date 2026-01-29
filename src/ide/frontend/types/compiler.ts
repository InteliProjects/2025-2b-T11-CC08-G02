export interface CompileRequest {
  source_code: string;
}

// export interface CompileResponse {
//   success: boolean;
//   javascript_code?: string;
//   error?: string;
//   ast_nodes?: number;
// }
/**
 * Tipos TypeScript para o compilador Physio Lang.
 *
 * Define interfaces para requisições e respostas da API de compilação
 * que integra análise léxica, sintática e geração de código JavaScript.
 */

/**
 * Requisição para compilar código Physio Lang.
 */
export interface CompileRequest {
  /** Código fonte Physio Lang (.phy) */
  source_code: string;
}

/**
 * Resposta de sucesso da compilação.
 */
export interface CompileSuccessResponse {
  /** Indica que a compilação foi bem-sucedida */
  success: true;
  /** Código JavaScript gerado */
  javascript_code: string;
  /** Número de instruções processadas */
  ast_nodes: number;
}

/**
 * Resposta de erro da compilação.
 */
export interface CompileErrorResponse {
  /** Indica que houve erro na compilação */
  success: false;
  /** Mensagem descritiva do erro */
  error: string;
  /** Linha onde ocorreu o erro (retornado diretamente pelo backend) */
  error_line?: number | null;
  /** Código JavaScript não é retornado em caso de erro */
  javascript_code?: null;
  /** Número de nós não é retornado em caso de erro */
  ast_nodes?: null;
}

/**
 * Resposta unificada da compilação.
 */
export type CompileResponse = CompileSuccessResponse | CompileErrorResponse;

/**
 * Type guard para verificar se a resposta é de sucesso.
 */
export function isCompileSuccessResponse(
  response: CompileResponse
): response is CompileSuccessResponse {
  return response.success === true;
}

/**
 * Type guard para verificar se a resposta é de erro.
 */
export function isCompileErrorResponse(
  response: CompileResponse
): response is CompileErrorResponse {
  return response.success === false;
}

/**
 * Extrai informações de linha do erro a partir da mensagem de erro.
 * O backend retorna erros no formato "Erro na linha X: mensagem"
 */
export function extractErrorLine(errorMessage: string): number | null {
  // Padrão: "Erro na linha X:" ou "linha X"
  const patterns = [
    /[Ll]inha\s+(\d+)/i,
    /line\s+(\d+)/i,
  ];

  for (const pattern of patterns) {
    const match = errorMessage.match(pattern);
    if (match && match[1]) {
      return parseInt(match[1], 10);
    }
  }

  return null;
}

/**
 * Determina o tipo de erro a partir da mensagem.
 */
export function getErrorType(errorMessage: string): 'lexical' | 'syntactic' | 'compilation' {
  const lowerMessage = errorMessage.toLowerCase();

  if (lowerMessage.includes('léxico') || lowerMessage.includes('lexico') || lowerMessage.includes('token')) {
    return 'lexical';
  }

  if (lowerMessage.includes('sintático') || lowerMessage.includes('sintatico') || lowerMessage.includes('esperado')) {
    return 'syntactic';
  }

  return 'compilation';
}
