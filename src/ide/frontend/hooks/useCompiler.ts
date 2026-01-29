/**
 * Hook React para compilação de código Physio Lang.
 *
 * Fornece funcionalidade para submeter código Physio Lang ao compilador
 * e gerenciar o estado da compilação (loading, código JS gerado, erros).
 */

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { compileCode } from '@/services/api';
import {
  CompileRequest,
  CompileResponse,
  isCompileSuccessResponse,
  isCompileErrorResponse,
  extractErrorLine,
  getErrorType,
} from '@/types/compiler';

interface UseCompilerResult {
  /** Função para submeter código para compilação */
  compile: (sourceCode: string) => Promise<CompileResponse>;

  /** Indica se a compilação está em progresso */
  isCompiling: boolean;

  /** Resultado da última compilação */
  result: CompileResponse | null;

  /** Código JavaScript gerado (apenas se sucesso) */
  javascriptCode: string | null;

  /** Número de instruções processadas (apenas se sucesso) */
  astNodes: number | null;

  /** Mensagem de erro (apenas se falha) */
  error: string | null;

  /** Linha do erro (extraída da mensagem, se disponível) */
  errorLine: number | null;

  /** Tipo do erro (lexical, syntactic, compilation) */
  errorType: 'lexical' | 'syntactic' | 'compilation' | null;

  /** Indica se a última compilação foi bem-sucedida */
  isSuccess: boolean;

  /** Indica se houve erro na última compilação */
  isError: boolean;

  /** Limpa o resultado da compilação */
  clearResult: () => void;
}

/**
 * Hook para compilação de código Physio Lang.
 *
 * Gerencia o estado da compilação, incluindo loading, código JS gerado e erros.
 * Utiliza React Query para gestão de requisições.
 *
 * @returns Objeto com funções e estados da compilação
 *
 * @example
 * ```typescript
 * function CodeEditor() {
 *   const {
 *     compile,
 *     isCompiling,
 *     javascriptCode,
 *     error,
 *     errorLine,
 *     errorType,
 *     isSuccess
 *   } = useCompiler();
 *
 *   const handleCompile = async () => {
 *     const code = editorRef.current.getValue();
 *     await compile(code);
 *   };
 *
 *   return (
 *     <div>
 *       <button onClick={handleCompile} disabled={isCompiling}>
 *         {isCompiling ? 'Compilando...' : 'Compilar Código'}
 *       </button>
 *
 *       {isSuccess && javascriptCode && (
 *         <div>
 *           <h3>Código JavaScript Gerado</h3>
 *           <pre>{javascriptCode}</pre>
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
export function useCompiler(): UseCompilerResult {
  const [result, setResult] = useState<CompileResponse | null>(null);

  const mutation = useMutation({
    mutationFn: (request: CompileRequest) => compileCode(request),
    onSuccess: (data) => {
      setResult(data);
    },
  });

  const compile = async (sourceCode: string): Promise<CompileResponse> => {
    const response = await mutation.mutateAsync({ source_code: sourceCode });
    return response;
  };

  const clearResult = () => {
    setResult(null);
    mutation.reset();
  };

  // Derivar estados a partir do resultado
  const javascriptCode = result && isCompileSuccessResponse(result) ? result.javascript_code : null;
  const astNodes = result && isCompileSuccessResponse(result) ? result.ast_nodes : null;
  const error = result && isCompileErrorResponse(result) ? result.error : null;
  // Usa error_line do backend se disponível, senão extrai da mensagem
  const errorLine = result && isCompileErrorResponse(result)
    ? (result.error_line ?? extractErrorLine(result.error))
    : null;
  const errorType = error ? getErrorType(error) : null;
  const isSuccess = result ? isCompileSuccessResponse(result) : false;
  const isError = result ? isCompileErrorResponse(result) : false;

  return {
    compile,
    isCompiling: mutation.isPending,
    result,
    javascriptCode,
    astNodes,
    error,
    errorLine,
    errorType,
    isSuccess,
    isError,
    clearResult,
  };
}

export default useCompiler;
