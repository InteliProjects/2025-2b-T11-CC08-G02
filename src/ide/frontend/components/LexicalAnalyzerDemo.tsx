/**
 * Exemplo de componente React para análise léxica de código Phy.
 * 
 * Este componente demonstra como integrar o analisador léxico
 * na interface do terapeuta, permitindo validação em tempo real
 * do código gerado pela IDE.
 */

'use client';

import { useState } from 'react';
import { useLexicalAnalysis } from '@/hooks/useLexicalAnalysis';
import { Token, TOKEN_COLORS } from '@/types/lexer';

export default function LexicalAnalyzerDemo() {
  const [code, setCode] = useState(`// Exemplo de código Phy
nome = "Roberto"
idade = 47
forca = 0

para i de 0 ate 3 {
    forca = ler_sensor("pressao")
    mostrar("Força: " + forca)
}`);

  const {
    analyze,
    isAnalyzing,
    tokens,
    error,
    errorLine,
    isSuccess,
    clearResult,
  } = useLexicalAnalysis();

  const handleAnalyze = async () => {
    await analyze(code, 'exemplo.phy');
  };

  const handleClear = () => {
    setCode('');
    clearResult();
  };

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            Analisador Léxico Phy
          </h1>
          <p className="text-gray-600">
            Valide seu código Phy e visualize os tokens identificados
          </p>
        </div>

        {/* Layout de 2 colunas */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Coluna 1: Editor */}
          <div className="space-y-4">
            <div className="bg-white rounded-lg shadow-sm border border-gray-200">
              <div className="px-4 py-3 border-b border-gray-200 flex justify-between items-center">
                <h2 className="font-semibold text-gray-900">
                  Editor de Código
                </h2>
                <span className="text-sm text-gray-500">
                  {code.split('\n').length} linhas
                </span>
              </div>
              
              <textarea
                value={code}
                onChange={(e) => setCode(e.target.value)}
                className="w-full h-96 p-4 font-mono text-sm resize-none focus:outline-none"
                placeholder="Digite seu código Phy aqui..."
              />
            </div>

            {/* Botões de ação */}
            <div className="flex gap-3">
              <button
                onClick={handleAnalyze}
                disabled={isAnalyzing || !code.trim()}
                className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-300 text-white font-medium py-3 px-4 rounded-lg transition-colors"
              >
                {isAnalyzing ? 'Analisando...' : 'Analisar Código'}
              </button>
              
              <button
                onClick={handleClear}
                className="bg-gray-200 hover:bg-gray-300 text-gray-700 font-medium py-3 px-4 rounded-lg transition-colors"
              >
                🗑️ Limpar
              </button>
            </div>
          </div>

          {/* Coluna 2: Resultados */}
          <div className="space-y-4">
            {/* Status */}
            {(isSuccess || error) && (
              <div
                className={`p-4 rounded-lg ${
                  isSuccess
                    ? 'bg-green-50 border border-green-200'
                    : 'bg-red-50 border border-red-200'
                }`}
              >
                {isSuccess && (
                  <div>
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-2xl">✅</span>
                      <h3 className="font-semibold text-green-900">
                        Análise bem-sucedida!
                      </h3>
                    </div>
                    <p className="text-green-700">
                      {tokens?.length || 0} tokens identificados
                    </p>
                  </div>
                )}

                {error && (
                  <div>
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-2xl">❌</span>
                      <h3 className="font-semibold text-red-900">
                        Erro léxico detectado
                      </h3>
                    </div>
                    <p className="text-red-700 mb-1">{error}</p>
                    {errorLine && (
                      <p className="text-red-600 text-sm">
                        Linha {errorLine}
                      </p>
                    )}
                  </div>
                )}
              </div>
            )}

            {/* Tabela de tokens */}
            {isSuccess && tokens && tokens.length > 0 && (
              <div className="bg-white rounded-lg shadow-sm border border-gray-200">
                <div className="px-4 py-3 border-b border-gray-200">
                  <h2 className="font-semibold text-gray-900">
                    Tokens Identificados
                  </h2>
                </div>
                
                <div className="overflow-x-auto max-h-96">
                  <table className="w-full text-sm">
                    <thead className="bg-gray-50 sticky top-0">
                      <tr>
                        <th className="px-4 py-2 text-left font-medium text-gray-700">
                          #
                        </th>
                        <th className="px-4 py-2 text-left font-medium text-gray-700">
                          Tipo
                        </th>
                        <th className="px-4 py-2 text-left font-medium text-gray-700">
                          Valor
                        </th>
                        <th className="px-4 py-2 text-left font-medium text-gray-700">
                          Linha
                        </th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-200">
                      {tokens.map((token, index) => (
                        <tr
                          key={index}
                          className="hover:bg-gray-50 transition-colors"
                        >
                          <td className="px-4 py-2 text-gray-500">
                            {index + 1}
                          </td>
                          <td
                            className="px-4 py-2 font-mono text-xs"
                            style={{
                              color: TOKEN_COLORS[token.tipo] || '#000000',
                            }}
                          >
                            {token.tipo}
                          </td>
                          <td className="px-4 py-2 font-mono text-xs">
                            {typeof token.valor === 'string'
                              ? `"${token.valor}"`
                              : token.valor}
                          </td>
                          <td className="px-4 py-2 text-gray-600">
                            {token.linha}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Estado vazio */}
            {!isSuccess && !error && !isAnalyzing && (
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-8 text-center">
                <div className="text-6xl mb-4">📝</div>
                <h3 className="text-lg font-semibold text-gray-900 mb-2">
                  Pronto para analisar
                </h3>
                <p className="text-gray-600">
                  Digite seu código Phy e clique em "Analisar Código" para ver
                  os tokens identificados
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Legenda de cores */}
        {isSuccess && tokens && tokens.length > 0 && (
          <div className="mt-8 bg-white rounded-lg shadow-sm border border-gray-200 p-6">
            <h3 className="font-semibold text-gray-900 mb-4">
              Legenda de Cores
            </h3>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
              <ColorLegendItem
                color="#0066CC"
                label="Tipos de dados"
                example="numero, texto"
              />
              <ColorLegendItem
                color="#CC0000"
                label="Palavras-chave"
                example="se, para, enquanto"
              />
              <ColorLegendItem
                color="#009900"
                label="Funções"
                example="mostrar, ler"
              />
              <ColorLegendItem
                color="#666666"
                label="Operadores"
                example="+, -, *, /, ="
              />
              <ColorLegendItem
                color="#FF6600"
                label="Números"
                example="10, 3.14"
              />
              <ColorLegendItem
                color="#008800"
                label="Strings"
                example='"texto"'
              />
              <ColorLegendItem
                color="#000000"
                label="Identificadores"
                example="nome, idade"
              />
              <ColorLegendItem
                color="#888888"
                label="Delimitadores"
                example="{ } ( ) [ ]"
              />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

// Componente auxiliar para legenda de cores
function ColorLegendItem({
  color,
  label,
  example,
}: {
  color: string;
  label: string;
  example: string;
}) {
  return (
    <div className="flex items-center gap-2">
      <div
        className="w-4 h-4 rounded"
        style={{ backgroundColor: color }}
      />
      <div>
        <div className="font-medium text-gray-900">{label}</div>
        <div className="text-xs text-gray-500 font-mono">{example}</div>
      </div>
    </div>
  );
}
