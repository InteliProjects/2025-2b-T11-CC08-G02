'use client';

import React, { useRef, useEffect, useCallback } from 'react';

interface CodeEditorProps {
  value: string;
  onChange: (value: string) => void;
  errorLine?: number | null;
  disabled?: boolean;
  placeholder?: string;
}

// Tokens da linguagem Phy para syntax highlighting
const PHY_KEYWORDS = [
  'numero', 'texto', 'lista', 'booleano',
  'se', 'senao', 'para', 'enquanto', 'de', 'ate',
  'verdadeiro', 'falso',
  'e', 'ou', 'nao'
];

const PHY_FUNCTIONS = [
  'mostrar', 'ler_sensor', 'esperar', 'tocar_som',
  'calibrar_sensor', 'vibrar', 'registrar_dado',
  'tamanho', 'adicionar', 'remover'
];

function tokenize(code: string): { type: string; value: string }[] {
  const tokens: { type: string; value: string }[] = [];
  let i = 0;

  while (i < code.length) {
    // Whitespace
    if (/\s/.test(code[i])) {
      let value = '';
      while (i < code.length && /\s/.test(code[i])) {
        value += code[i];
        i++;
      }
      tokens.push({ type: 'whitespace', value });
      continue;
    }

    // Comments (// ...)
    if (code[i] === '/' && code[i + 1] === '/') {
      let value = '';
      while (i < code.length && code[i] !== '\n') {
        value += code[i];
        i++;
      }
      tokens.push({ type: 'comment', value });
      continue;
    }

    // Strings
    if (code[i] === '"') {
      let value = code[i];
      i++;
      while (i < code.length && code[i] !== '"') {
        value += code[i];
        i++;
      }
      if (i < code.length) {
        value += code[i];
        i++;
      }
      tokens.push({ type: 'string', value });
      continue;
    }

    // Numbers
    if (/\d/.test(code[i])) {
      let value = '';
      while (i < code.length && /[\d.]/.test(code[i])) {
        value += code[i];
        i++;
      }
      tokens.push({ type: 'number', value });
      continue;
    }

    // Identifiers and keywords
    if (/[a-zA-Z_áàâãéèêíïóôõöúçÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇ]/.test(code[i])) {
      let value = '';
      while (i < code.length && /[a-zA-Z0-9_áàâãéèêíïóôõöúçÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇ]/.test(code[i])) {
        value += code[i];
        i++;
      }

      if (PHY_KEYWORDS.includes(value)) {
        tokens.push({ type: 'keyword', value });
      } else if (PHY_FUNCTIONS.includes(value)) {
        tokens.push({ type: 'function', value });
      } else {
        tokens.push({ type: 'identifier', value });
      }
      continue;
    }

    // Operators
    if (/[+\-*/%=<>!&|]/.test(code[i])) {
      let value = code[i];
      i++;
      // Check for two-character operators
      if (i < code.length && /[=&|]/.test(code[i])) {
        value += code[i];
        i++;
      }
      tokens.push({ type: 'operator', value });
      continue;
    }

    // Brackets and punctuation
    if (/[(){}[\],]/.test(code[i])) {
      tokens.push({ type: 'punctuation', value: code[i] });
      i++;
      continue;
    }

    // Unknown character
    tokens.push({ type: 'unknown', value: code[i] });
    i++;
  }

  return tokens;
}

function highlightLine(lineCode: string): React.ReactNode[] {
  const tokens = tokenize(lineCode);

  return tokens.map((token, index) => {
    let className = '';

    switch (token.type) {
      case 'keyword':
        className = 'text-purple-400 font-semibold';
        break;
      case 'function':
        className = 'text-yellow-400';
        break;
      case 'string':
        className = 'text-green-400';
        break;
      case 'number':
        className = 'text-orange-400';
        break;
      case 'comment':
        className = 'text-gray-500 italic';
        break;
      case 'operator':
        className = 'text-pink-400';
        break;
      case 'punctuation':
        className = 'text-gray-400';
        break;
      case 'identifier':
        className = 'text-white';
        break;
      default:
        className = 'text-white';
    }

    // Preserve whitespace
    if (token.type === 'whitespace') {
      return <span key={index}>{token.value}</span>;
    }

    return (
      <span key={index} className={className}>
        {token.value}
      </span>
    );
  });
}

export default function CodeEditor({
  value,
  onChange,
  errorLine,
  disabled = false,
  placeholder = 'Digite o código Phy aqui...',
}: CodeEditorProps) {
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const highlightRef = useRef<HTMLDivElement>(null);
  const lineNumbersRef = useRef<HTMLDivElement>(null);

  const lines = value.split('\n');

  // Sync scroll between textarea and highlight overlay
  const syncScroll = useCallback(() => {
    if (textareaRef.current && highlightRef.current && lineNumbersRef.current) {
      highlightRef.current.scrollTop = textareaRef.current.scrollTop;
      highlightRef.current.scrollLeft = textareaRef.current.scrollLeft;
      lineNumbersRef.current.scrollTop = textareaRef.current.scrollTop;
    }
  }, []);

  useEffect(() => {
    const textarea = textareaRef.current;
    if (textarea) {
      textarea.addEventListener('scroll', syncScroll);
      return () => textarea.removeEventListener('scroll', syncScroll);
    }
  }, [syncScroll]);

  // Scroll to error line when it changes
  useEffect(() => {
    if (errorLine && textareaRef.current) {
      const lineHeight = 24; // leading-6 = 1.5rem = 24px
      const padding = 16; // py-4 = 1rem = 16px
      const scrollPosition = (errorLine - 1) * lineHeight + padding - (textareaRef.current.clientHeight / 2);

      textareaRef.current.scrollTop = Math.max(0, scrollPosition);
      syncScroll();
    }
  }, [errorLine, syncScroll]);

  // Handle tab key
  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Tab') {
      e.preventDefault();
      const textarea = e.currentTarget;
      const start = textarea.selectionStart;
      const end = textarea.selectionEnd;

      const newValue = value.substring(0, start) + '    ' + value.substring(end);
      onChange(newValue);

      // Set cursor position after tab
      setTimeout(() => {
        textarea.selectionStart = textarea.selectionEnd = start + 4;
      }, 0);
    }
  };

  return (
    <div className="relative font-mono text-sm bg-gray-900 rounded-lg overflow-hidden border border-gray-700" style={{ height: '65vh' }}>
      {/* Line Numbers */}
      <div
        ref={lineNumbersRef}
        className="absolute left-0 top-0 bottom-0 w-12 bg-gray-800 border-r border-gray-700 overflow-hidden select-none"
        style={{ zIndex: 2 }}
      >
        <div className="py-4">
          {lines.map((_, index) => {
            const lineNumber = index + 1;
            const isErrorLine = errorLine === lineNumber;

            return (
              <div
                key={index}
                className={`px-2 text-right leading-6 ${
                  isErrorLine
                    ? 'bg-red-500/30 text-red-300 font-bold'
                    : 'text-gray-500'
                }`}
              >
                {lineNumber}
              </div>
            );
          })}
        </div>
      </div>

      {/* Syntax Highlighted Code (read-only overlay) */}
      <div
        ref={highlightRef}
        className="absolute left-12 top-0 right-0 bottom-0 overflow-hidden pointer-events-none"
        style={{ zIndex: 1 }}
        aria-hidden="true"
      >
        <div className="p-4 whitespace-pre-wrap break-words">
          {lines.map((line, index) => {
            const lineNumber = index + 1;
            const isErrorLine = errorLine === lineNumber;

            return (
              <div
                key={index}
                className={`leading-6 ${
                  isErrorLine ? 'bg-red-500/20 -mx-4 px-4 rounded' : ''
                }`}
              >
                {line === '' ? '\u00A0' : highlightLine(line)}
              </div>
            );
          })}
        </div>
      </div>

      {/* Actual Textarea (transparent, for input) */}
      <textarea
        ref={textareaRef}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyDown={handleKeyDown}
        disabled={disabled}
        placeholder={placeholder}
        className="relative w-full pl-16 pr-4 py-4 bg-transparent text-transparent caret-white resize-none focus:outline-none leading-6"
        style={{
          zIndex: 3,
          caretColor: 'white',
          height: '65vh',
        }}
        spellCheck={false}
        autoCapitalize="off"
        autoComplete="off"
        autoCorrect="off"
      />

      {/* Placeholder when empty */}
      {!value && (
        <div
          className="absolute left-16 top-4 text-gray-500 pointer-events-none whitespace-pre-wrap"
          style={{ zIndex: 0 }}
        >
          {placeholder}
        </div>
      )}
    </div>
  );
}
