// ==========================================
// CÓDIGO GERADO PELO COMPILADOR PHYSIO
// ==========================================

// --- Runtime / Funções Nativas ---
function mostrar(msg) { console.log(msg); }
async function ler(msg) {
    console.log('[INPUT SOLICITADO]: ' + msg);
    return 'valor_simulado';
}
function ler_sensor() {
    // Tenta ler do objeto global se existir (integração IDE)
    if (typeof window !== 'undefined' && window.RehabHardware) {
        return window.RehabHardware.readGrip();
    }
    // Fallback: Simulação
    const val = Math.floor(Math.random() * 100);
    console.log('[SENSOR] Leitura: ' + val);
    return val;
}
function adicionar(lista, item) { lista.push(item); }
function remover(lista) { return lista.pop(); }
function tamanho(obj) { return obj.length; }
function esperar(segundos) {
    const start = Date.now();
    let current = null;
    do { current = Date.now(); } while (current - start < segundos * 1000);
}

// --- Programa do Usuário ---
async function main() {
  let nome_atividade = "Exercício de Preensão com Bolinha de Borracha";
  let paciente = "Mateus";
  let repeticoes = 0;
  iniciar_rotina(nome_atividade, 60);
  mostrar("Iniciando atividade...");
  for (let i = 1; i < 3; i++) {
    var _t0 = "Repetição " + i;
    mostrar(_t0);
    mostrar("Agarre a bolinha de borracha com toda a mão.");
    let forca = ler_sensor("pressao");
    registrar_dado("preensao_forca", forca);
    mostrar("Mantenha a preensão por 10 segundos.");
    for (let t = 1; t < 10; t++) {
      var _t1 = "Tempo: " + t;
      var _t2 = _t1 + "s";
      mostrar(_t2);
      esperar(1);
    }
    mostrar("Solte a bolinha de borracha.");
    esperar(2);
    mostrar("Agarre a bolinha usando a ponta dos dedos.");
    let forca = ler_sensor("pressao");
    registrar_dado("preensao_polpa", forca);
    mostrar("Mantenha a preensão por 8 segundos.");
    for (let t = 1; t < 8; t++) {
      var _t3 = "Tempo: " + t;
      var _t4 = _t3 + "s";
      mostrar(_t4);
      esperar(1);
    }
    mostrar("Solte a bolinha de borracha.");
    esperar(2);
  }
  gerar_relatorio(paciente);
}

// Executar
main().catch(console.error);