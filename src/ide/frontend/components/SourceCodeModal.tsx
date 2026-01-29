'use client';

import { useState, useEffect, useRef } from 'react';
import {
  X,
  Save,
  AlertCircle,
  CheckCircle,
  Code2,
  Terminal,
  FileCode,
  Loader2,
} from 'lucide-react';
import { Button } from '@/components/ui/button';
import { useCompiler } from '@/hooks/useCompiler';
import CodeEditor from '@/components/CodeEditor';
import api from '@/services/api';

interface SourceCodeModalProps {
  isOpen: boolean;
  onClose: () => void;
  activityId: number;
  initialCode: string;
  onSave: () => void;
}

export default function SourceCodeModal({
  isOpen,
  onClose,
  activityId,
  initialCode,
  onSave,
}: SourceCodeModalProps) {
  const [code, setCode] = useState(initialCode);
  const [isSaving, setIsSaving] = useState(false);
  const [saveError, setSaveError] = useState<string | null>(null);
  const [saveSuccess, setSaveSuccess] = useState(false);
  const [showJsCode, setShowJsCode] = useState(false);

  const contentRef = useRef<HTMLDivElement>(null);
  const messagesRef = useRef<HTMLDivElement>(null);

  const {
    compile,
    isCompiling,
    javascriptCode,
    astNodes,
    error,
    errorLine,
    errorType,
    isSuccess,
    clearResult,
  } = useCompiler();

  // Update code when initialCode changes
  useEffect(() => {
    setCode(initialCode);
  }, [initialCode]);

  // Scroll to messages when they appear
  useEffect(() => {
    if ((error || isSuccess || saveError || saveSuccess) && messagesRef.current) {
      messagesRef.current.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  }, [error, isSuccess, saveError, saveSuccess]);

  if (!isOpen) return null;

  const handleSave = async () => {
    // Clear previous messages
    clearResult();
    setSaveError(null);
    setSaveSuccess(false);

    // First, compile the code to validate
    setIsSaving(true);
    const compileResult = await compile(code);

    if (!compileResult.success) {
      // Compilation failed, show error and stop
      setIsSaving(false);
      return;
    }

    // Compilation passed, save to database (both source and generated JS)
    try {
      await api.put(`/api/activities/${activityId}`, {
        source_code: code,
        javascript_code: compileResult.success ? compileResult.javascript_code : null,
      });

      setSaveSuccess(true);
      onSave();
    } catch (err: any) {
      setSaveError(err.response?.data?.detail || 'Erro ao salvar código fonte');
    } finally {
      setIsSaving(false);
    }
  };

  const handleCodeChange = (newCode: string) => {
    setCode(newCode);
    clearResult();
    setSaveError(null);
    setSaveSuccess(false);
  };

  const getErrorTypeLabel = () => {
    switch (errorType) {
      case 'lexical':
        return 'Erro Léxico';
      case 'syntactic':
        return 'Erro Sintático';
      default:
        return 'Erro de Compilação';
    }
  };

  const getErrorTypeColor = () => {
    switch (errorType) {
      case 'lexical':
        return 'bg-orange-500';
      case 'syntactic':
        return 'bg-red-500';
      default:
        return 'bg-red-600';
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4">
      <div className="w-full max-w-6xl max-h-[95vh] bg-white rounded-xl shadow-2xl flex flex-col overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-gray-200 px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gray-100 rounded-lg">
              <FileCode className="h-5 w-5 text-gray-700" />
            </div>
            <div>
              <h2 className="text-lg font-semibold text-gray-900">
                Editor de Código
              </h2>
              <p className="text-xs text-gray-500">
                Linguagem Physio Lang (.phy)
              </p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-2 text-gray-400 hover:text-gray-600 hover:bg-gray-100 rounded-lg transition-colors"
            aria-label="Fechar modal"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        {/* Content */}
        <div ref={contentRef} className="flex-1 overflow-auto p-6 space-y-4">
          {/* Editor Section */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Terminal className="h-4 w-4 text-gray-500" />
                <span className="text-sm font-medium text-gray-700">
                  Código Fonte
                </span>
              </div>
              <div className="flex items-center gap-3 text-xs text-gray-500">
                <span className="px-2 py-1 bg-gray-200 rounded">
                  {code.split('\n').length} linhas
                </span>
                <span className="px-2 py-1 bg-gray-200 rounded">
                  {code.length} caracteres
                </span>
              </div>
            </div>

            <CodeEditor
              value={code}
              onChange={handleCodeChange}
              errorLine={errorLine}
              disabled={isSaving || isCompiling}
              placeholder={'// Digite seu código Physio Lang aqui...\n// Exemplo:\nnumero forca = ler_sensor()\nse forca > 50 {\n    mostrar("Bom trabalho!")\n}'}
            />
          </div>

          {/* Messages Container */}
          <div ref={messagesRef}>
          {/* Error Message */}
          {error && (
            <div className="rounded-xl bg-red-50 border-2 border-red-200 overflow-hidden animate-in slide-in-from-top-2 duration-300">
              <div className={`${getErrorTypeColor()} px-4 py-2 flex items-center gap-2`}>
                <AlertCircle className="h-4 w-4 text-white" />
                <span className="text-sm font-semibold text-white">
                  {getErrorTypeLabel()}
                </span>
                {errorLine !== null && (
                  <span className="ml-auto text-xs bg-white/20 px-2 py-0.5 rounded text-white">
                    Linha {errorLine}
                  </span>
                )}
              </div>
              <div className="p-4">
                <p className="text-sm text-red-800 font-mono">{error}</p>
                {errorLine !== null && (
                  <p className="mt-2 text-xs text-red-600">
                    Verifique a linha destacada no editor acima
                  </p>
                )}
              </div>
            </div>
          )}

          {/* Success Message */}
          {isSuccess && javascriptCode && (
            <div className="space-y-3 animate-in slide-in-from-top-2 duration-300">
              <div className="rounded-xl bg-green-50 border-2 border-green-200 overflow-hidden">
                <div className="bg-green-500 px-4 py-2 flex items-center gap-2">
                  <CheckCircle className="h-4 w-4 text-white" />
                  <span className="text-sm font-semibold text-white">
                    Compilação Bem-sucedida
                  </span>
                  <span className="ml-auto text-xs bg-white/20 px-2 py-0.5 rounded text-white">
                    {astNodes} instruções
                  </span>
                </div>
                <div className="p-4">
                  <p className="text-sm text-green-800">
                    O código foi analisado e compilado com sucesso! O JavaScript foi gerado.
                  </p>
                </div>
              </div>

              {/* JavaScript Code Accordion */}
              <div className="rounded-xl border-2 border-gray-200 overflow-hidden bg-white">
                <button
                  onClick={() => setShowJsCode(!showJsCode)}
                  className="w-full px-4 py-3 flex items-center justify-between hover:bg-gray-50 transition-colors"
                >
                  <div className="flex items-center gap-2">
                    <Code2 className="h-4 w-4 text-amber-500" />
                    <span className="font-medium text-gray-900">
                      Código JavaScript Gerado
                    </span>
                    <span className="text-xs text-gray-400 bg-gray-100 px-2 py-0.5 rounded">
                      .js
                    </span>
                  </div>
                  <svg
                    className={`h-5 w-5 text-gray-400 transition-transform duration-200 ${
                      showJsCode ? 'rotate-180' : ''
                    }`}
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M19 9l-7 7-7-7"
                    />
                  </svg>
                </button>

                {showJsCode && (
                  <div className="border-t border-gray-200">
                    <div className="bg-gray-900 p-4 overflow-x-auto">
                      <pre className="text-sm font-mono text-gray-100 whitespace-pre">
                        {javascriptCode}
                      </pre>
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Save Error */}
          {saveError && (
            <div className="rounded-xl bg-red-50 border-2 border-red-200 p-4 animate-in slide-in-from-top-2 duration-300">
              <div className="flex items-start gap-3">
                <AlertCircle className="h-5 w-5 text-red-600 shrink-0 mt-0.5" />
                <div>
                  <h4 className="font-semibold text-red-900">Erro ao Salvar</h4>
                  <p className="text-sm text-red-700 mt-1">{saveError}</p>
                </div>
              </div>
            </div>
          )}

          {/* Save Success */}
          {saveSuccess && (
            <div className="rounded-xl bg-emerald-50 border-2 border-emerald-200 p-4 animate-in slide-in-from-top-2 duration-300">
              <div className="flex items-center gap-3">
                <CheckCircle className="h-5 w-5 text-emerald-600" />
                <p className="text-sm font-medium text-emerald-800">
                  Código salvo com sucesso!
                </p>
              </div>
            </div>
          )}
          </div>
        </div>

        {/* Footer */}
        <div className="border-t border-gray-200 bg-gray-50 px-6 py-4 flex items-center justify-between">
          <div className="text-xs text-gray-400">
            Pressione <kbd className="px-1.5 py-0.5 bg-gray-200 rounded border border-gray-300 text-gray-600">Tab</kbd> para indentar
          </div>
          <div className="flex gap-3">
            <Button
              variant="outline"
              onClick={onClose}
              disabled={isSaving || isCompiling}
            >
              Cancelar
            </Button>
            <Button
              onClick={handleSave}
              disabled={isSaving || isCompiling || !code.trim()}
              className="gap-2 bg-gray-900 hover:bg-black text-white px-6 py-2 font-medium shadow-lg hover:shadow-xl transition-all disabled:bg-gray-400"
            >
              {isSaving || isCompiling ? (
                <>
                  <Loader2 className="h-4 w-4 animate-spin" />
                  {isCompiling ? 'Compilando...' : 'Salvando...'}
                </>
              ) : (
                <>
                  <Save className="h-4 w-4" />
                  Compilar e Salvar
                </>
              )}
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
