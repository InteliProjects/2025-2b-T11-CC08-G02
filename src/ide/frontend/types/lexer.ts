/**
 * Tipos TypeScript para análise léxica da linguagem Phy.
 * 
 * Define interfaces para tokens, requisições e respostas da API
 * de análise léxica, garantindo type-safety no frontend.
 */

/**
 * Representa um token individual identificado pelo analisador léxico.
 */
export interface Token {
  /** Tipo do token (ex: 'IDENTIFICADOR', 'NUMERO', 'OPERADOR_SOMA') */
  tipo: string;
  
  /** Valor literal do token */
  valor: string | number;
  
  /** Número da linha onde o token foi encontrado no código fonte */
  linha: number;
}

/**
 * Requisição para análise léxica de código Phy.
 */
export interface LexicalAnalysisRequest {
  /** Código fonte Phy a ser analisado */
  code: string;
  
  /** Nome do arquivo (opcional, para referência) */
  filename?: string;
}

/**
 * Resposta de sucesso da análise léxica.
 */
export interface LexicalAnalysisSuccessResponse {
  /** Indica que a análise foi bem-sucedida */
  success: true;
  
  /** Lista de tokens identificados no código */
  tokens: Token[];
  
  /** Número total de tokens encontrados */
  token_count: number;
  
  /** Nome do arquivo analisado (se fornecido na requisição) */
  filename?: string;
}

/**
 * Resposta de erro da análise léxica.
 */
export interface LexicalAnalysisErrorResponse {
  /** Indica que houve erro na análise */
  success: false;
  
  /** Mensagem descritiva do erro léxico */
  error: string;
  
  /** Linha onde o erro ocorreu (se identificável) */
  error_line?: number;
  
  /** Nome do arquivo analisado (se fornecido na requisição) */
  filename?: string;
}

/**
 * Resposta unificada da análise léxica.
 * 
 * Pode representar tanto sucesso quanto erro, sendo necessário
 * verificar o campo 'success' para determinar o tipo.
 */
export type LexicalAnalysisResponse = 
  | LexicalAnalysisSuccessResponse 
  | LexicalAnalysisErrorResponse;

/**
 * Type guard para verificar se a resposta é de sucesso.
 * 
 * @param response - Resposta da análise léxica
 * @returns true se for uma resposta de sucesso
 * 
 * @example
 * ```typescript
 * const response = await analyzeLexical({ code: "numero x = 10" });
 * if (isSuccessResponse(response)) {
 *   console.log(`${response.token_count} tokens encontrados`);
 *   response.tokens.forEach(token => console.log(token));
 * } else {
 *   console.error(`Erro na linha ${response.error_line}: ${response.error}`);
 * }
 * ```
 */
export function isSuccessResponse(
  response: LexicalAnalysisResponse
): response is LexicalAnalysisSuccessResponse {
  return response.success === true;
}

/**
 * Type guard para verificar se a resposta é de erro.
 * 
 * @param response - Resposta da análise léxica
 * @returns true se for uma resposta de erro
 * 
 * @example
 * ```typescript
 * const response = await analyzeLexical({ code: 'texto msg = "sem fechar' });
 * if (isErrorResponse(response)) {
 *   showErrorNotification(response.error);
 *   highlightErrorLine(response.error_line);
 * }
 * ```
 */
export function isErrorResponse(
  response: LexicalAnalysisResponse
): response is LexicalAnalysisErrorResponse {
  return response.success === false;
}

/**
 * Tipos de tokens da linguagem Phy.
 * 
 * Enum com todos os tipos possíveis de tokens reconhecidos
 * pelo analisador léxico.
 */
export enum TokenType {
  // Tipos de dados
  TIPO_NUMERO = "TIPO_NUMERO",
  TIPO_TEXTO = "TIPO_TEXTO",
  TIPO_LOGICO = "TIPO_LOGICO",
  TIPO_LISTA = "TIPO_LISTA",
  
  // Valores booleanos
  VALOR_VERDADEIRO = "VALOR_VERDADEIRO",
  VALOR_FALSO = "VALOR_FALSO",
  
  // Palavras-chave
  PALAVRA_SE = "PALAVRA_SE",
  PALAVRA_SENAO = "PALAVRA_SENAO",
  PALAVRA_PARA = "PALAVRA_PARA",
  PALAVRA_ENQUANTO = "PALAVRA_ENQUANTO",
  PALAVRA_DE = "PALAVRA_DE",
  PALAVRA_ATE = "PALAVRA_ATE",
  
  // Funções nativas
  FUNCAO_MOSTRAR = "FUNCAO_MOSTRAR",
  FUNCAO_LER = "FUNCAO_LER",
  
  // Operadores aritméticos
  OPERADOR_ATRIBUICAO = "OPERADOR_ATRIBUICAO",
  OPERADOR_SOMA = "OPERADOR_SOMA",
  OPERADOR_SUB = "OPERADOR_SUB",
  OPERADOR_MUL = "OPERADOR_MUL",
  OPERADOR_DIV = "OPERADOR_DIV",
  
  // Operadores relacionais
  OPERADOR_MAIOR = "OPERADOR_MAIOR",
  OPERADOR_MENOR = "OPERADOR_MENOR",
  OPERADOR_MAIOR_IGUAL = "OPERADOR_MAIOR_IGUAL",
  OPERADOR_MENOR_IGUAL = "OPERADOR_MENOR_IGUAL",
  OPERADOR_IGUAL = "OPERADOR_IGUAL",
  
  // Operadores lógicos
  OPERADOR_E = "OPERADOR_E",
  OPERADOR_OU = "OPERADOR_OU",
  OPERADOR_NAO = "OPERADOR_NAO",
  
  // Delimitadores
  DELIMITADOR_ABRE_BLOCO = "DELIMITADOR_ABRE_BLOCO",
  DELIMITADOR_FECHA_BLOCO = "DELIMITADOR_FECHA_BLOCO",
  DELIMITADOR_ABRE_PARENTESES = "DELIMITADOR_ABRE_PARENTESES",
  DELIMITADOR_FECHA_PARENTESES = "DELIMITADOR_FECHA_PARENTESES",
  DELIMITADOR_ABRE_COLCHETE = "DELIMITADOR_ABRE_COLCHETE",
  DELIMITADOR_FECHA_COLCHETE = "DELIMITADOR_FECHA_COLCHETE",
  DELIMITADOR_VIRGULA = "DELIMITADOR_VIRGULA",
  DELIMITADOR_COMENTARIO = "DELIMITADOR_COMENTARIO",
  
  // Literais e identificadores
  NUMERO = "NUMERO",
  TEXTO = "TEXTO",
  IDENTIFICADOR = "IDENTIFICADOR",
}

/**
 * Mapa de cores para highlight de sintaxe baseado no tipo de token.
 * Útil para criar um editor com syntax highlighting.
 */
export const TOKEN_COLORS: Record<string, string> = {
  // Tipos de dados - azul
  TIPO_NUMERO: "#0066CC",
  TIPO_TEXTO: "#0066CC",
  TIPO_LOGICO: "#0066CC",
  TIPO_LISTA: "#0066CC",
  
  // Valores booleanos - roxo
  VALOR_VERDADEIRO: "#9933FF",
  VALOR_FALSO: "#9933FF",
  
  // Palavras-chave - vermelho escuro
  PALAVRA_SE: "#CC0000",
  PALAVRA_SENAO: "#CC0000",
  PALAVRA_PARA: "#CC0000",
  PALAVRA_ENQUANTO: "#CC0000",
  PALAVRA_DE: "#CC0000",
  PALAVRA_ATE: "#CC0000",
  
  // Funções - verde
  FUNCAO_MOSTRAR: "#009900",
  FUNCAO_LER: "#009900",
  
  // Operadores - cinza escuro
  OPERADOR_ATRIBUICAO: "#666666",
  OPERADOR_SOMA: "#666666",
  OPERADOR_SUB: "#666666",
  OPERADOR_MUL: "#666666",
  OPERADOR_DIV: "#666666",
  OPERADOR_MAIOR: "#666666",
  OPERADOR_MENOR: "#666666",
  OPERADOR_MAIOR_IGUAL: "#666666",
  OPERADOR_MENOR_IGUAL: "#666666",
  OPERADOR_IGUAL: "#666666",
  OPERADOR_E: "#666666",
  OPERADOR_OU: "#666666",
  OPERADOR_NAO: "#666666",
  
  // Literais
  NUMERO: "#FF6600",  // laranja
  TEXTO: "#008800",   // verde escuro
  
  // Identificadores - preto
  IDENTIFICADOR: "#000000",
  
  // Delimitadores - cinza
  DELIMITADOR_ABRE_BLOCO: "#888888",
  DELIMITADOR_FECHA_BLOCO: "#888888",
  DELIMITADOR_ABRE_PARENTESES: "#888888",
  DELIMITADOR_FECHA_PARENTESES: "#888888",
  DELIMITADOR_ABRE_COLCHETE: "#888888",
  DELIMITADOR_FECHA_COLCHETE: "#888888",
  DELIMITADOR_VIRGULA: "#888888",
};
