import { useState, useRef, useEffect, useCallback } from 'react';
import { compileCode } from '@/services/api';
import { SensorReading } from './useSensorData';

interface LogEntry {
  timestamp: string;
  message: string;
  type: 'info' | 'error' | 'success';
}

interface RehabHardwareBridge {
  readGrip: () => number;
}

declare global {
  interface Window {
    RehabHardware?: RehabHardwareBridge;
  }
}

export function useActivityExecution() {
  const [logs, setLogs] = useState<LogEntry[]>([]);
  const [isRunning, setIsRunning] = useState(false);
  const [isCompiling, setIsCompiling] = useState(false);
  
  const sensorRef = useRef<number>(0);
  
  const inputResolverRef = useRef<((value: string) => void) | null>(null);

  const addLog = useCallback((message: string, type: 'info' | 'error' | 'success' = 'info') => {
    setLogs(prev => [...prev, {
      timestamp: new Date().toLocaleTimeString(),
      message,
      type
    }]);
  }, []);

  /**
   * Atualiza o valor do sensor que será lido pelo código gerado
   * @param reading Leitura completa dos sensores
   */
  const updateSensorValue = useCallback((reading: SensorReading) => {
    // Ajustar essa lógica dependendo do que o ler_sensor() retornar
    const maxForce = Math.max(
      reading.thumb,
      reading.index,
      reading.middle,
      reading.ring,
      reading.pinky
    );
    sensorRef.current = maxForce;
  }, []);

  /**
   * Executa o código fonte Phy
   */
  const executeCode = async (sourceCode: string) => {
    setIsRunning(true);
    setLogs([]);
    
    try {
      // 1. Compilação (Backend)
      addLog('Compilando atividade...', 'info');
      setIsCompiling(true);
      
      const result = await compileCode(sourceCode);
      setIsCompiling(false);

      if (!result.success || !result.javascript_code) {
        throw new Error(result.error || 'Erro desconhecido na compilação');
      }

      addLog('Compilação concluída. Iniciando execução...', 'success');

      // 2. Preparar Ambiente (Runtime Bridge)
      window.RehabHardware = {
        readGrip: () => {
          return sensorRef.current;
        }
      };

      const originalConsoleLog = console.log;
      console.log = (...args) => {
        const message = args.map(arg => String(arg)).join(' ');
        
        if (!message.includes('[SENSOR SIMULADO]')) {
           addLog(message, 'info');
        }
        originalConsoleLog(...args);
      };

      // 3. Execução
      try {
        const runScript = new Function(result.javascript_code);
        await runScript();
      } catch (execError) {
        throw new Error(`Erro de execução: ${execError}`);
      } finally {
        console.log = originalConsoleLog;
      }

    } catch (error: unknown) {
      const errorMessage = error instanceof Error ? error.message : String(error);
      addLog(errorMessage, 'error');
    } finally {
      setIsRunning(false);
      setIsCompiling(false);
    }
  };

  return {
    logs,
    isRunning,
    isCompiling,
    executeCode,
    updateSensorValue
  };
}