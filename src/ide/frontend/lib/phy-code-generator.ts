/**
 * Gerador de código Phy para atividades terapêuticas.
 * 
 * Converte a configuração de uma atividade em código fonte
 * da linguagem Phy, seguindo a especificação da linguagem.
 */

import { GripType } from '@/types';

export interface ActivityStep {
  id: string;
  type: 'grip' | 'hold' | 'release' | 'free_movement';
  gripType?: GripType;
  duration?: number;
  description?: string;
}

export interface ActivityConfig {
  name: string;
  patient_name?: string;
  steps: ActivityStep[];
}

/**
 * Gera código Phy completo para uma atividade terapêutica.
 * 
 * @param config - Configuração da atividade
 * @returns Código fonte Phy
 * 
 * @example
 * ```typescript
 * const code = generatePhyCode({
 *   name: "Exercício de Preensão Manual",
 *   patient_name: "Roberto Ferreira",
 *   steps: [
 *     { id: '1', type: 'grip', gripType: 'pinch' },
 *     { id: '2', type: 'hold', duration: 5 },
 *     { id: '3', type: 'release' }
 *   ]
 * });
 * ```
 */
export function generatePhyCode(config: ActivityConfig): string {
  const lines: string[] = [];
  
  // Cabeçalho com comentário descritivo
  lines.push('// Código gerado automaticamente pela IDE RehabSense');
  lines.push(`// Atividade: ${config.name}`);
  
  if (config.patient_name) {
    lines.push(`// Paciente: ${config.patient_name}`);
  }
  
  lines.push('');
  
  // Declaração de variáveis iniciais
  lines.push('// Variáveis da atividade');
  lines.push(`nome_atividade = "${config.name}"`);
  
  if (config.patient_name) {
    lines.push(`paciente = "${config.patient_name}"`);
  }
  
  lines.push('repeticoes = 0');
  lines.push('forca_total = 0');
  lines.push('');
  
  // Iniciar rotina
  lines.push('// Iniciar rotina terapêutica');
  lines.push(`iniciar_rotina(nome_atividade, ${calculateTotalDuration(config.steps)})`);
  lines.push('');
  
  // Mensagem de boas-vindas
  if (config.patient_name) {
    lines.push(`mostrar("Bem-vindo, " + paciente + "!")`);
  } else {
    lines.push('mostrar("Iniciando atividade: " + nome_atividade)');
  }
  
  lines.push('mostrar("Prepare-se para iniciar os exercícios")');
  lines.push('esperar(2)');
  lines.push('');
  
  // Loop principal de execução dos passos
  if (config.steps.length > 0) {
    lines.push('// Execução dos passos da atividade');
    lines.push('para i de 1 ate 3 {');
    lines.push('    mostrar("Repetição " + i)');
    lines.push('    repeticoes = repeticoes + 1');
    lines.push('');
    
    // Gerar código para cada passo
    config.steps.forEach((step, index) => {
      lines.push(`    // Passo ${index + 1}: ${step.description || getStepDescription(step)}`);
      lines.push(...generateStepCode(step, '    '));
      lines.push('');
    });
    
    lines.push('    mostrar("Repetição concluída!")');
    lines.push('    esperar(2)');
    lines.push('}');
    lines.push('');
  }
  
  // Finalização e relatório
  lines.push('// Finalização e geração de relatório');
  lines.push('mostrar("Atividade concluída!")');
  lines.push('mostrar("Total de repetições: " + repeticoes)');
  
  if (config.patient_name) {
    lines.push(`gerar_relatorio(paciente)`);
  } else {
    lines.push('gerar_relatorio(nome_atividade)');
  }
  
  return lines.join('\n');
}

/**
 * Gera código Phy para um passo individual da atividade.
 */
function generateStepCode(step: ActivityStep, indent: string = ''): string[] {
  const lines: string[] = [];
  
  switch (step.type) {
    case 'grip':
      const gripType = step.gripType || 'palmar';
      lines.push(`${indent}mostrar("Realize a preensão: ${gripType}")`);
      lines.push(`${indent}forca = ler_sensor("pressao")`);
      lines.push(`${indent}registrar_dado("preensao_${gripType}", forca)`);
      lines.push(`${indent}forca_total = forca_total + forca`);
      lines.push(`${indent}mostrar("Força registrada: " + forca)`);
      break;
      
    case 'hold':
      const duration = step.duration || 5;
      lines.push(`${indent}mostrar("Mantenha a preensão por ${duration} segundos")`);
      lines.push(`${indent}para t de 1 ate ${duration} {`);
      lines.push(`${indent}    forca = ler_sensor("pressao")`);
      lines.push(`${indent}    registrar_dado("manutencao", forca)`);
      lines.push(`${indent}    mostrar("Tempo: " + t + "s - Força: " + forca)`);
      lines.push(`${indent}    esperar(1)`);
      lines.push(`${indent}}`);
      break;
      
    case 'release':
      lines.push(`${indent}mostrar("Solte a preensão")`);
      lines.push(`${indent}esperar(1)`);
      lines.push(`${indent}forca = ler_sensor("pressao")`);
      lines.push(`${indent}se forca < 10 {`);
      lines.push(`${indent}    mostrar("Preensão liberada com sucesso")`);
      lines.push(`${indent}}`);
      lines.push(`${indent}senao {`);
      lines.push(`${indent}    mostrar("Ainda há tensão, relaxe mais")`);
      lines.push(`${indent}}`);
      break;

    case 'free_movement':
      const freeDesc = step.description || 'Execute o movimento livre';
      lines.push(`${indent}mostrar("Movimento Livre: ${freeDesc}")`);
      lines.push(`${indent}mostrar("Realize o movimento indicado pelo terapeuta")`);
      lines.push(`${indent}esperar(3)`);
      lines.push(`${indent}forca = ler_sensor("pressao")`);
      lines.push(`${indent}registrar_dado("movimento_livre", forca)`);
      lines.push(`${indent}mostrar("Movimento registrado")`);
      break;
  }

  return lines;
}

/**
 * Calcula duração total estimada da atividade em segundos.
 */
function calculateTotalDuration(steps: ActivityStep[]): number {
  let total = 0;

  steps.forEach(step => {
    switch (step.type) {
      case 'grip':
        total += 3; // Tempo estimado para realizar preensão
        break;
      case 'hold':
        total += (step.duration || 5) + 1; // Duração + tempo de leitura
        break;
      case 'release':
        total += 2; // Tempo para liberar
        break;
      case 'free_movement':
        total += 5; // Tempo estimado para movimento livre (3s mínimo + overhead)
        break;
    }
  });

  // Multiplicar por 3 repetições + overhead
  return (total * 3) + 10;
}

/**
 * Gera descrição legível de um passo.
 */
function getStepDescription(step: ActivityStep): string {
  switch (step.type) {
    case 'grip':
      return `Preensão ${step.gripType || 'padrão'}`;
    case 'hold':
      return `Manter por ${step.duration || 5}s`;
    case 'release':
      return 'Soltar preensão';
    case 'free_movement':
      return step.description || 'Movimento livre';
    default:
      return 'Passo desconhecido';
  }
}

/**
 * Valida se uma configuração de atividade está completa.
 */
export function validateActivityConfig(config: ActivityConfig): {
  valid: boolean;
  errors: string[];
} {
  const errors: string[] = [];
  
  if (!config.name || config.name.trim().length === 0) {
    errors.push('Nome da atividade é obrigatório');
  }
  
  if (!config.steps || config.steps.length === 0) {
    errors.push('A atividade deve ter pelo menos um passo');
  }
  
  config.steps.forEach((step, index) => {
    if (step.type === 'grip' && !step.gripType) {
      errors.push(`Passo ${index + 1}: Tipo de preensão não especificado`);
    }
    
    if (step.type === 'hold' && (!step.duration || step.duration <= 0)) {
      errors.push(`Passo ${index + 1}: Duração inválida`);
    }
  });
  
  return {
    valid: errors.length === 0,
    errors,
  };
}
