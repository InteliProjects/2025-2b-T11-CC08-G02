/**
 * Hook React para análise léxica de código Phy.
 * 
 * Fornece funcionalidade para submeter código Phy ao analisador léxico
 * e gerenciar o estado da análise (loading, tokens, erros).
 */

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { analyzeLexical } from '@/services/api';
import { 
  LexicalAnalysisRequest, 
  LexicalAnalysisResponse,
  Token,
  isSuccessResponse,
  isErrorResponse
} from '@/types/lexer';

interface UseLexicalAnalysisResult {
  /** Função para submeter código para análise */
  analyze: (code: string, filename?: string) => Promise<LexicalAnalysisResponse>;
  
  /** Indica se a análise está em progresso */
  isAnalyzing: boolean;
  
  /** Resultado da última análise */
  result: LexicalAnalysisResponse | null;
  
  /** Tokens extraídos (apenas se sucesso) */
  tokens: Token[] | null;
  
  /** Mensagem de erro (apenas se falha) */
  error: string | null;
  
  /** Linha do erro (apenas se falha) */
  errorLine: number | null;
  
  /** Indica se a última análise foi bem-sucedida */
  isSuccess: boolean;
  
  /** Indica se houve erro na última análise */
  isError: boolean;
  
  /** Limpa o resultado da análise */
  clearResult: () => void;
}

/**
 * Hook para análise léxica de código Phy.
 * 
 * Gerencia o estado da análise léxica, incluindo loading, resultados e erros.
 * Utiliza React Query para cache e gestão de requisições.
 * 
 * @returns Objeto com funções e estados da análise léxica
 * 
 * @example
 * ```typescript
 * function CodeEditor() {
 *   const { 
 *     analyze, 
 *     isAnalyzing, 
 *     tokens, 
 *     error, 
 *     errorLine,
 *     isSuccess 
 *   } = useLexicalAnalysis();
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
 *       {isSuccess && tokens && (
 *         <div>
 *           <h3>{tokens.length} tokens encontrados</h3>
 *           <TokenList tokens={tokens} />
 *         </div>
 *       )}
 *       
 *       {error && (
 *         <div className="error">
 *           <p>{error}</p>
 *           {errorLine && <p>Linha: {errorLine}</p>}
 *         </div>
 *       )}
 *     </div>
 *   );
 * }
 * ```
 */
export function useLexicalAnalysis(): UseLexicalAnalysisResult {
  const [result, setResult] = useState<LexicalAnalysisResponse | null>(null);

  const mutation = useMutation({
    mutationFn: (request: LexicalAnalysisRequest) => analyzeLexical(request),
    onSuccess: (data) => {
      setResult(data);
    },
  });

  const analyze = async (
    code: string, 
    filename?: string
  ): Promise<LexicalAnalysisResponse> => {
    const response = await mutation.mutateAsync({ code, filename });
    return response;
  };

  const clearResult = () => {
    setResult(null);
    mutation.reset();
  };

  // Derivar estados a partir do resultado
  const tokens = result && isSuccessResponse(result) ? result.tokens : null;
  const error = result && isErrorResponse(result) ? result.error : null;
  const errorLine = result && isErrorResponse(result) ? result.error_line ?? null : null;
  const isSuccess = result ? isSuccessResponse(result) : false;
  const isError = result ? isErrorResponse(result) : false;

  return {
    analyze,
    isAnalyzing: mutation.isPending,
    result,
    tokens,
    error,
    errorLine,
    isSuccess,
    isError,
    clearResult,
  };
}

/**
 * Hook simplificado para validação rápida de código.
 * 
 * Útil para validações em tempo real durante digitação.
 * Retorna apenas se o código é válido ou não, sem detalhes.
 * 
 * @example
 * ```typescript
 * function LiveCodeValidator({ code }: { code: string }) {
 *   const { validate, isValid, errorMessage } = useCodeValidator();
 *   
 *   useEffect(() => {
 *     // Debounce para não validar a cada tecla
 *     const timer = setTimeout(() => validate(code), 500);
 *     return () => clearTimeout(timer);
 *   }, [code]);
 *   
 *   return (
 *     <div className={isValid ? 'valid' : 'invalid'}>
 *       {errorMessage && <span>{errorMessage}</span>}
 *     </div>
 *   );
 * }
 * ```
 */
export function useCodeValidator() {
  const { analyze, isAnalyzing, result } = useLexicalAnalysis();

  const validate = async (code: string) => {
    await analyze(code);
  };

  const isValid = result ? isSuccessResponse(result) : null;
  const errorMessage = result && isErrorResponse(result) ? result.error : null;

  return {
    validate,
    isValidating: isAnalyzing,
    isValid,
    errorMessage,
  };
}

export default useLexicalAnalysis;
