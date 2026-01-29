// ==========================================
// CÓDIGO GERADO PELO COMPILADOR PHYSIO
// ==========================================

// --- Runtime / Funções Nativas ---
function mostrar(msg) { console.log(msg); } // Wrapper de saída padrão
async function ler(msg) {
    console.log('[INPUT SOLICITADO]: ' + msg);
    return 'valor_simulado';
}
function ler_sensor() {
    // Tenta ler do objeto global se existir (integração IDE)
    if (typeof window !== 'undefined' && window.RehabHardware) {
        return window.RehabHardware.readGrip();
    }
    // Fallback: Simulação para testes locais sem hardware
    const val = Math.floor(Math.random() * 100);
    console.log('[SENSOR] Leitura: ' + val);
    return val;
}
function adicionar(lista, item) { lista.push(item); }
function remover(lista) { return lista.pop(); }
function tamanho(obj) { return obj.length; }
function esperar(segundos) {
    // Espera ativa simples usada apenas como placeholder
    const start = Date.now();
    let current = null;
    do { current = Date.now(); } while (current - start < segundos * 1000);
}

// --- Programa do Usuário ---
async function main() {
  // Lê dois valores do usuário (simulados durante os testes)
  let x = await ler();
  let y = await ler();
  // Verifica se o dígito informado é válido (0 a 9)
  var _t0 = y < 0;
  var _t1 = y > 9;
  var _t2 = _t0 || _t1;
  if (_t2) {
    mostrar("O dígito y deve estar entre 0 e 9");
  }
  else {
    let encontrado = false;
    var _t3 = x > 0;
    // Enquanto houver dígitos em x, verifica o último dígito
    while (_t3) {
      var _t4 = x / 10;
      var _t5 = _t4 * 10;
      var _t6 = x - _t5;
      let digito_atual = _t6;
      var _t7 = digito_atual === y;
      if (_t7) {
        // Marca que encontramos o dígito buscado
        let encontrado = true;
      }
      var _t8 = x / 10;
      let x = _t8;
    }
    // Produz saída dependendo se o dígito foi encontrado
    var _t9 = encontrado === true;
    if (_t9) {
      mostrar("O número CONTÉM o dígito");
    }
    else {
      mostrar("O número NÃO CONTÉM o dígito");
    }
  }
}

// Executar
main().catch(console.error);
