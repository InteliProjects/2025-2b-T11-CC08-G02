/**
 * Tipos TypeScript para análise sintática da linguagem Phy.
 * 
 * Define interfaces para AST (Árvore Sintática Abstrata), requisições 
 * e respostas da API de análise sintática.
 */

/**
 * Nó base da AST - todos os nós específicos estendem este tipo
 */
export interface ASTNode {
  /** Tipo do nó da AST */
  tipo: string;
}

/**
 * Nó raiz do programa
 */
export interface ProgramaNode extends ASTNode {
  tipo: 'Programa';
  instrucoes: ASTNode[];
  quantidade_instrucoes: number;
}

/**
 * Nó de declaração de variável
 */
export interface DeclaracaoNode extends ASTNode {
  tipo: 'Declaracao';
  tipo_variavel: string;
  identificador: string;
  expressao: ASTNode;
}

/**
 * Nó de atribuição
 */
export interface AtribuicaoNode extends ASTNode {
  tipo: 'Atribuicao';
  identificador: string;
  expressao: ASTNode;
}

/**
 * Nó de estrutura condicional (Se/Senao)
 */
export interface SeNode extends ASTNode {
  tipo: 'Se';
  condicao: ASTNode;
  bloco_se: ASTNode[];
  bloco_senao?: ASTNode[];
}

/**
 * Nó de laço Para
 */
export interface ParaNode extends ASTNode {
  tipo: 'Para';
  variavel: string;
  inicio: ASTNode;
  fim: ASTNode;
  bloco: ASTNode[];
}

/**
 * Nó de laço Enquanto
 */
export interface EnquantoNode extends ASTNode {
  tipo: 'Enquanto';
  condicao: ASTNode;
  bloco: ASTNode[];
}

/**
 * Nó de chamada de função
 */
export interface ChamadaFuncaoNode extends ASTNode {
  tipo: 'ChamadaFuncao';
  nome: string;
  argumentos: ASTNode[];
}

/**
 * Nó de expressão binária (operações com dois operandos)
 */
export interface ExpressaoBinariaNode extends ASTNode {
  tipo: 'ExpressaoBinaria';
  operador: string;
  esquerda: ASTNode;
  direita: ASTNode;
}

/**
 * Nó de expressão unária (operações com um operando)
 */
export interface ExpressaoUnariaNode extends ASTNode {
  tipo: 'ExpressaoUnaria';
  operador: string;
  operando: ASTNode;
}

/**
 * Nó de acesso a lista
 */
export interface AcessoListaNode extends ASTNode {
  tipo: 'AcessoLista';
  identificador: string;
  indice: ASTNode;
}

/**
 * Nó literal (valores constantes)
 */
export interface LiteralNode extends ASTNode {
  tipo: 'Literal';
  valor: string | number | boolean | any[];
  tipo_literal: string;
}

/**
 * Nó identificador (referência a variável)
 */
export interface IdentificadorNode extends ASTNode {
  tipo: 'Identificador';
  nome: string;
}

/**
 * Requisição para análise sintática de código Phy.
 */
export interface SyntacticAnalysisRequest {
  /** Código fonte Phy a ser analisado */
  code: string;
  
  /** Nome do arquivo (opcional, para referência) */
  filename?: string;
}

/**
 * Resposta de sucesso da análise sintática.
 */
export interface SyntacticAnalysisSuccessResponse {
  /** Indica que a análise foi bem-sucedida */
  success: true;
  
  /** Árvore sintática abstrata em formato JSON */
  ast: ProgramaNode;
  
  /** Representação textual hierárquica da AST */
  ast_textual: string;
  
  /** Número total de tokens processados */
  token_count: number;
  
  /** Nome do arquivo analisado (se fornecido na requisição) */
  filename?: string;
}

/**
 * Resposta de erro da análise sintática.
 */
export interface SyntacticAnalysisErrorResponse {
  /** Indica que houve erro na análise */
  success: false;
  
  /** Mensagem descritiva do erro */
  error: string;
  
  /** Linha onde o erro ocorreu (se identificável) */
  error_line?: number;
  
  /** Tipo do erro: 'lexical', 'syntactic' ou 'internal' */
  error_type: 'lexical' | 'syntactic' | 'internal';
  
  /** Nome do arquivo analisado (se fornecido na requisição) */
  filename?: string;
}

/**
 * Resposta unificada da análise sintática.
 * 
 * Pode representar tanto sucesso quanto erro, sendo necessário
 * verificar o campo 'success' para determinar o tipo.
 */
export type SyntacticAnalysisResponse = 
  | SyntacticAnalysisSuccessResponse 
  | SyntacticAnalysisErrorResponse;

/**
 * Type guard para verificar se a resposta é de sucesso.
 * 
 * @param response - Resposta da análise sintática
 * @returns true se for uma resposta de sucesso
 * 
 * @example
 * ```typescript
 * const response = await analyzeSyntax({ code: "numero x = 10" });
 * if (isSyntacticSuccessResponse(response)) {
 *   console.log('AST:', response.ast);
 *   console.log('Tokens processados:', response.token_count);
 * } else {
 *   console.error(`Erro ${response.error_type}: ${response.error}`);
 * }
 * ```
 */
export function isSyntacticSuccessResponse(
  response: SyntacticAnalysisResponse
): response is SyntacticAnalysisSuccessResponse {
  return response.success === true;
}

/**
 * Type guard para verificar se a resposta é de erro.
 * 
 * @param response - Resposta da análise sintática
 * @returns true se for uma resposta de erro
 * 
 * @example
 * ```typescript
 * const response = await analyzeSyntax({ code: 'se x > 5 {' });
 * if (isSyntacticErrorResponse(response)) {
 *   showErrorNotification(response.error);
 *   if (response.error_line) {
 *     highlightErrorLine(response.error_line);
 *   }
 * }
 * ```
 */
export function isSyntacticErrorResponse(
  response: SyntacticAnalysisResponse
): response is SyntacticAnalysisErrorResponse {
  return response.success === false;
}

/**
 * Tipo de erro de análise
 */
export type AnalysisErrorType = 'lexical' | 'syntactic' | 'internal';

/**
 * Mapa de cores para visualização de diferentes tipos de nós da AST
 */
export const AST_NODE_COLORS: Record<string, string> = {
  Programa: '#1a1a1a',
  Declaracao: '#0066CC',
  Atribuicao: '#0066CC',
  Se: '#CC0000',
  Para: '#CC0000',
  Enquanto: '#CC0000',
  ChamadaFuncao: '#009900',
  ExpressaoBinaria: '#666666',
  ExpressaoUnaria: '#666666',
  AcessoLista: '#9933FF',
  Literal: '#FF6600',
  Identificador: '#000000',
};

/**
 * Descrições legíveis para tipos de nós da AST
 */
export const AST_NODE_LABELS: Record<string, string> = {
  Programa: 'Programa',
  Declaracao: 'Declaração de Variável',
  Atribuicao: 'Atribuição',
  Se: 'Condicional (Se/Senão)',
  Para: 'Laço Para',
  Enquanto: 'Laço Enquanto',
  ChamadaFuncao: 'Chamada de Função',
  ExpressaoBinaria: 'Operação Binária',
  ExpressaoUnaria: 'Operação Unária',
  AcessoLista: 'Acesso a Lista',
  Literal: 'Valor Literal',
  Identificador: 'Identificador',
};
