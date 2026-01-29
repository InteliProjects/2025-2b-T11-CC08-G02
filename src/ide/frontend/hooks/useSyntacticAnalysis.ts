/**
 * Hook React para análise sintática de código Phy.
 * 
 * Fornece funcionalidade para submeter código Phy ao analisador sintático
 * e gerenciar o estado da análise (loading, AST, erros).
 */

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { analyzeSyntax } from '@/services/api';
import { 
  SyntacticAnalysisRequest, 
  SyntacticAnalysisResponse,
  ProgramaNode,
  isSyntacticSuccessResponse,
  isSyntacticErrorResponse,
  AnalysisErrorType
} from '@/types/parser';

interface UseSyntacticAnalysisResult {
  /** Função para submeter código para análise */
  analyze: (code: string, filename?: string) => Promise<SyntacticAnalysisResponse>;
  
  /** Indica se a análise está em progresso */
  isAnalyzing: boolean;
  
  /** Resultado da última análise */
  result: SyntacticAnalysisResponse | null;
  
  /** AST (apenas se sucesso) */
  ast: ProgramaNode | null;
  
  /** Representação textual da AST (apenas se sucesso) */
  astTextual: string | null;
  
  /** Número de tokens processados (apenas se sucesso) */
  tokenCount: number | null;
  
  /** Mensagem de erro (apenas se falha) */
  error: string | null;
  
  /** Linha do erro (apenas se falha) */
  errorLine: number | null;
  
  /** Tipo do erro (apenas se falha) */
  errorType: AnalysisErrorType | null;
  
  /** Indica se a última análise foi bem-sucedida */
  isSuccess: boolean;
  
  /** Indica se houve erro na última análise */
  isError: boolean;
  
  /** Limpa o resultado da análise */
  clearResult: () => void;
}

/**
 * Hook para análise sintática de código Phy.
 * 
 * Gerencia o estado da análise sintática, incluindo loading, AST e erros.
 * Utiliza React Query para cache e gestão de requisições.
 * 
 * @returns Objeto com funções e estados da análise sintática
 * 
 * @example
 * ```typescript
 * function CodeEditor() {
 *   const { 
 *     analyze, 
 *     isAnalyzing, 
 *     ast,
 *     astTextual, 
 *     error, 
 *     errorLine,
 *     errorType,
 *     isSuccess 
 *   } = useSyntacticAnalysis();
 *   
 *   const handleAnalyze = async () => {
 *     const code = editorRef.current.getValue();
 *     await analyze(code, 'exercicio.phy');
 *   };
 *   
 *   return (
 *     <div>
 *       <button onClick={handleAnalyze} disabled={isAnalyzing}>
 *         {isAnalyzing ? 'Analisando...' : 'Analisar Código'}
 *       </button>
 *       
 *       {isSuccess && ast && (
 *         <div>
 *           <h3>Análise Sintática Concluída</h3>
 *           <p>{ast.quantidade_instrucoes} instruções encontradas</p>
 *           <pre>{astTextual}</pre>
 *         </div>
 *       )}
 *       
 *       {error && (
 *         <div className="error">
 *           <p>Erro {errorType}: {error}</p>
 *           {errorLine && <p>Linha: {errorLine}</p>}
 *         </div>
 *       )}
 *     </div>
 *   );
 * }
 * ```
 */
export function useSyntacticAnalysis(): UseSyntacticAnalysisResult {
  const [result, setResult] = useState<SyntacticAnalysisResponse | null>(null);

  const mutation = useMutation({
    mutationFn: (request: SyntacticAnalysisRequest) => analyzeSyntax(request),
    onSuccess: (data) => {
      setResult(data);
    },
  });

  const analyze = async (
    code: string, 
    filename?: string
  ): Promise<SyntacticAnalysisResponse> => {
    const response = await mutation.mutateAsync({ code, filename });
    return response;
  };

  const clearResult = () => {
    setResult(null);
    mutation.reset();
  };

  // Derivar estados a partir do resultado
  const ast = result && isSyntacticSuccessResponse(result) ? result.ast : null;
  const astTextual = result && isSyntacticSuccessResponse(result) ? result.ast_textual : null;
  const tokenCount = result && isSyntacticSuccessResponse(result) ? result.token_count : null;
  const error = result && isSyntacticErrorResponse(result) ? result.error : null;
  const errorLine = result && isSyntacticErrorResponse(result) ? result.error_line ?? null : null;
  const errorType = result && isSyntacticErrorResponse(result) ? result.error_type : null;
  const isSuccess = result ? isSyntacticSuccessResponse(result) : false;
  const isError = result ? isSyntacticErrorResponse(result) : false;

  return {
    analyze,
    isAnalyzing: mutation.isPending,
    result,
    ast,
    astTextual,
    tokenCount,
    error,
    errorLine,
    errorType,
    isSuccess,
    isError,
    clearResult,
  };
}

/**
 * Hook simplificado para validação completa de código.
 * 
 * Útil para validações que precisam garantir que o código
 * está sintaticamente correto, não apenas lexicamente.
 * 
 * @example
 * ```typescript
 * function CodeValidator({ code }: { code: string }) {
 *   const { validate, isValid, errorMessage, errorType } = useFullCodeValidator();
 *   
 *   useEffect(() => {
 *     const timer = setTimeout(() => validate(code), 500);
 *     return () => clearTimeout(timer);
 *   }, [code]);
 *   
 *   return (
 *     <div className={isValid ? 'valid' : 'invalid'}>
 *       {errorMessage && (
 *         <span>
 *           {errorType === 'lexical' ? '❌ Erro Léxico' : '⚠️ Erro Sintático'}: 
 *           {errorMessage}
 *         </span>
 *       )}
 *     </div>
 *   );
 * }
 * ```
 */
export function useFullCodeValidator() {
  const { analyze, isAnalyzing, result, errorType } = useSyntacticAnalysis();

  const validate = async (code: string) => {
    await analyze(code);
  };

  const isValid = result ? isSyntacticSuccessResponse(result) : null;
  const errorMessage = result && isSyntacticErrorResponse(result) ? result.error : null;

  return {
    validate,
    isValidating: isAnalyzing,
    isValid,
    errorMessage,
    errorType,
  };
}

export default useSyntacticAnalysis;
