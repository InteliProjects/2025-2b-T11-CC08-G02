# Manual do Terapeuta

**Plataforma IDE de Reabilitação**

**Versão:** 1.0

**Público-alvo:** Fisioterapeutas e Profissionais de Reabilitação

## Sumário

1. [Introdução](#1-introdução)
2. [Instalação e Acesso](#2-instalação-e-acesso)
3. [Primeiros Passos](#3-primeiros-passos)
4. [Uso no Dia a Dia](#4-uso-no-dia-a-dia-tempo-de-execução)
   - 4.1. [Conectando o Dispositivo](#conectando-o-dispositivo-luva-sensorial)
   - 4.2. [Executando uma Sessão](#executando-uma-sessão)
   - 4.3. [Durante a Execução](#durante-a-execução)
   - 4.4. [Pós-Sessão (Resultados)](#pós-sessão-resultados)
5. [Apoio da IA (Assistente Virtual)](#5-apoio-da-ia-assistente-virtual)
6. [Interpretando os Feedbacks da IDE](#6-interpretando-os-feedbacks-da-ide)
7. [Dúvidas Frequentes (FAQ) e Resolução de Problemas](#7-dúvidas-frequentes-faq-e-resolução-de-problemas)
8. [Cuidados de Uso e Manutenção](#8-cuidados-de-uso-e-manutenção)
9. [Sugestões de Atividades Terapêuticas](#9-sugestões-de-atividades-terapêuticas)
10. [Privacidade e Segurança](#10-privacidade-e-segurança)

---

## 1. Introdução

Bem-vindo à **Plataforma IDE RehabSense**. Esta ferramenta foi desenvolvida para modernizar a prescrição e o acompanhamento de sessões de fisioterapia.

### O que é?

É um **"laboratório digital"** onde você pode criar, salvar e executar rotinas de exercícios (chamadas aqui de **Atividades**) de forma padronizada. Ao invés de apenas anotar em papel algo como *"fazer 3 séries de 10"*, você pode criar um roteiro digital que se conecta a sensores e dispositivos para medir o desempenho do paciente em tempo real.

### Para que serve?

* **Padronização:** Garante que o protocolo seja seguido exatamente como planejado.
* **Registro Automático:** O sistema guarda o histórico do que foi executado.
* **Monitoramento:** Se houver sensores conectados, você vê dados (como amplitude de movimento) na tela.

> ⚠️ **Atenção:** Esta ferramenta é um apoio tecnológico. Ela não substitui o seu julgamento clínico, a experiência enquanto terapeuta ou a avaliação presencial.

## 2. Instalação e Acesso

A plataforma funciona diretamente no seu navegador de internet, como um website comum.

### Requisitos Mínimos

* Computador ou Tablet com acesso à internet.
* Navegador atualizado (Google Chrome, Edge, Safari, ou outros que suportem conexão Bluetooth).
* *(Recomendado)* Sensores ou dispositivos compatíveis para coleta de dados.

### Como Acessar

1. Abra seu navegador.
2. Digite o endereço da plataforma (ex: `http://localhost:3000` ou o endereço fornecido pela TI).
3. Você verá a tela de **Login**.

### Criando sua Conta

Se for seu primeiro acesso:

1. Na tela de Login, clique em **"Não tem uma conta? Registre-se"**.
2. Preencha seu **Nome**, **Email** e defina uma **Senha** segura.
3. Clique em **Criar Conta**.
4. Você será redirecionado para o painel principal (**Dashboard**).

## 3. Primeiros Passos

Antes de atender, vamos entender os conceitos básicos da ferramenta.

### O que é a "Linguagem PHY"?

Não se assuste com o termo *"código"*. Na nossa plataforma, a linguagem é apenas uma forma organizada de escrever a receita do exercício.

* **Atividade:** É a sessão completa ou um exercício específico.
* **Passos:** O que o paciente deve fazer.
* **Repetições:** Quantas vezes fazer.

### Tutorial Rápido

#### 1. Cadastrar um Paciente Fictício

Para começar, crie um paciente de teste.

1. No menu lateral, clique em **Pacientes**.
2. Clique no botão **Novo Paciente**.
3. Preencha:

   * **Nome:** "João Teste"
   * **Condição Clínica:** "Tendinite ombro direito"
   * **Nível de Dor (EVA):** 5

4. Clique em **Salvar**.

#### 2. Criar sua Primeira Atividade

1. No menu lateral, clique em **Atividades**.
2. Clique em **Nova Atividade**.
3. Dê um título (ex: *"Mobilidade de Ombro"*).
4. No editor de texto, você escreverá o roteiro. Se tiver dúvidas, a IA pode ajudar (veremos na [seção 5](#5-apoio-da-ia-assistente-virtual)).
5. Clique em **Salvar**.

## 4. Uso no Dia a Dia (Tempo de Execução)

Este é o fluxo que você fará durante os atendimentos.

### Gerenciando Pacientes

Mantenha os dados clínicos atualizados. Antes da sessão:

1. Vá em **Pacientes**.
2. Busque o paciente do dia.
3. Clique em **Editar** para atualizar o nível de dor atual ou observações sobre a evolução desde a última visita.

### Conectando o Dispositivo (Luva Sensorial)

Antes de executar uma atividade, é importante conectar a luva sensorial para capturar dados em tempo real.

**Passo a Passo:**

1. **Verifique os Requisitos:**
   - Navegador compatível: Google Chrome, Edge ou Opera (suporte a Web Bluetooth)
   - Bluetooth do computador/tablet deve estar ativado
   - Luva sensorial com bateria carregada (CR2032)

2. **Conecte a Luva:**
   - No canto superior direito da tela, localize o botão **"Conectar Luva"** (ícone Bluetooth)
   - Clique no botão
   - Uma janela do navegador solicitará permissão para acessar dispositivos Bluetooth - clique em **"Permitir"**
   - Selecione o dispositivo **"E32ZE"** na lista de dispositivos disponíveis
   - Aguarde alguns segundos até aparecer a mensagem de conexão bem-sucedida

3. **Verifique a Conexão:**
   - O botão mudará para **"Desconectar"** quando conectado
   - Um indicador verde aparecerá mostrando que o dispositivo está ativo
   - Se houver erro, verifique se a bateria da luva está funcionando e tente novamente

**Dicas:**
- Mantenha a luva próxima ao computador (até 10 metros)
- Evite interferências de outros dispositivos Bluetooth próximos
- Se a conexão cair durante o uso, clique em **"Conectar"** novamente

### Executando uma Sessão

1. Vá para a lista de **Atividades**.
2. Escolha o protocolo desejado e clique em **Executar** (ícone de *Play*).
3. Selecione o **Paciente** que fará o exercício.
4. *(Recomendado)* Verifique se a luva está conectada antes de iniciar.

### Durante a Execução

* A tela mostrará o passo atual (ex: *"Flexão de cotovelo"*).
* O sistema pode contar o tempo ou aguardar o sinal dos sensores.
* Você pode pausar ou interromper a atividade a qualquer momento se o paciente sentir desconforto.

### Pós-Sessão (Resultados)

Ao finalizar, o sistema gera um relatório completo com os resultados da sessão.

**Visualizando Resultados:**

1. **Acesse os Resultados:**
   - Após finalizar uma atividade, você será redirecionado para a página de resultados
   - Ou acesse através do menu: clique na atividade executada e selecione **"Ver Resultados"**

2. **Informações Disponíveis:**
   - **Resumo Geral:** Tempo total, número de repetições completadas, taxa de sucesso
   - **Status por Passo:** Cada passo da atividade mostra se foi completado com sucesso, parcialmente ou falhou
   - **Gráficos:**
     - Distribuição de resultados (gráfico de barras)
     - Força ao longo dos passos (gráfico de linha)
   - **Dados dos Sensores:** Valores de pressão capturados durante cada passo

3. **Histórico do Paciente:**
   - Todos os resultados ficam salvos automaticamente
   - Acesse o histórico através do perfil do paciente
   - Compare evolução entre sessões diferentes

**Interpretando os Gráficos:**
- **Gráfico de Barras:** Mostra quantos passos foram completados com sucesso (verde), parcialmente (amarelo) ou falharam (vermelho)
- **Gráfico de Linha:** Mostra a variação de força aplicada ao longo dos passos, útil para identificar padrões de movimento

## 5. Apoio da IA (Assistente Virtual)

A plataforma possui um assistente inteligente para ajudar na criação dos roteiros.

### Para que serve a IA?

O assistente de IA deve ser usada principalmente para criação de novas tarefas sem a necessidade de customização manual. Você pode conversar com a IA para especificar melhor como quer que a atividade seja criada especificamente.

**Como Usar:**

1. Acesse a seção **"Assistente IA"** no menu lateral (ou clique em **"Criar com IA"** na lista de atividades)
2. Descreva a atividade desejada em português natural, por exemplo:
   - *"Crie uma atividade de preensão para o paciente @João com 3 repetições de 5 segundos cada"*
   - *"Quero um exercício de pinça para fortalecimento dos dedos"*
3. A IA fará perguntas para coletar detalhes (repetições, duração, tipo de preensão)
4. Revise os parâmetros sugeridos pela IA
5. Confirme a criação da atividade no chat
6. A atividade será criada automaticamente com código Physio Lang gerado

> ⚠️ **Atenção:** Para criar uma atividade para um paciente específico, é necessário especificar o nome do paciente utilizando `@` (ex: Crie uma atividade X para o paciente @João). Após digitar esse símbolo, uma lista com os nomes de todos os pacientes aparecerá para facilitar a seleção.
> **Recomendação:** Busque fazer a criação de atividades em apenas 1 mensagem, isto é, procure especificar e fornecer detalhes sobre como a atividade ser feita na mesma mensagem em que pedir a criação da atividade. Isso ajuda nosso agente a entender melhor seus comandos e a criar resultados melhores!

**Exemplo de Prompt Eficiente:**
```
"Crie uma atividade de preensão para o paciente @Maria Silva com as seguintes características:
- Tipo: preensão de força (power grip)
- 5 repetições
- Cada repetição deve durar 3 segundos
- Objetivo: fortalecimento após cirurgia de punho"
```

A IA entenderá todos os detalhes e criará a atividade automaticamente.

## 6. Interpretando os Feedbacks da IDE

Durante a criação e edição de atividades, a IDE fornece feedback em tempo real sobre o código Physio Lang. É importante entender o que cada tipo de mensagem significa.

### Tipos de Feedback

#### **✅ Código Válido**
Quando o código está correto, você verá:
- Ícone verde de check ✓
- Mensagem: *"Código válido"*
- Botão de compilar habilitado

**O que fazer:** Você pode salvar e executar a atividade normalmente.

#### **⚠️ Erro Léxico (Laranja)**
Indica que há um problema na escrita básica do código:
- Badge laranja com texto *"Erro Léxico"*
- Linha com erro destacada em vermelho
- Mensagem específica do erro

**Exemplos comuns:**
- *"Caractere não reconhecido '&' na linha 3"* → Remova o caractere inválido
- *"String não terminada na linha 5"* → Feche as aspas da string
- *"Número malformado na linha 2"* → Verifique a escrita do número

**O que fazer:** Corrija o erro indicado na linha destacada e tente novamente.

#### **❌ Erro Sintático (Vermelho)**
Indica que a estrutura do código está incorreta:
- Badge vermelho com texto *"Erro Sintático"*
- Linha com erro destacada
- Mensagem descrevendo o que estava esperado

**Exemplos comuns:**
- *"Esperado 'DELIMITADOR_FECHA_BLOCO', encontrado 'EOF'"* → Falta fechar um bloco com `}`
- *"Esperado operador, encontrado identificador"* → Falta operador entre expressões
- *"Estrutura de laço malformada"* → Verifique a sintaxe do `para` ou `enquanto`

**O que fazer:** Revise a estrutura do código na linha indicada. Use o botão **"Validar"** para ver detalhes do erro.

#### **🔴 Erro Semântico (Vermelho Escuro)**
Indica que o código tem problemas lógicos ou de tipos:
- Badge vermelho escuro com texto *"Erro Semântico"*
- Mensagem detalhada sobre o problema

**Exemplos comuns:**
- *"Variável 'x' não foi declarada antes do uso"* → Declare a variável antes de usá-la
- *"Tipo incompatível: esperado 'numero', mas expressão retorna 'texto'"* → Corrija o tipo da variável ou valor
- *"Variável 'forca' não foi inicializada"* → Atribua um valor inicial à variável

**O que fazer:** Corrija o problema lógico indicado. O sistema mostra exatamente qual variável ou operação está causando o erro.

### Dicas para Resolver Erros

1. **Leia a mensagem completa:** A IDE indica exatamente qual é o problema
2. **Verifique a linha destacada:** O erro geralmente está na linha indicada ou próxima a ela
3. **Use o botão Validar:** Clique em **"Validar"** para ver detalhes completos do erro
4. **Revise exemplos:** Consulte a documentação da linguagem para ver exemplos corretos
5. **Use a IA:** Se estiver com dificuldade, peça ajuda ao assistente IA para corrigir o código

### Feedback Durante Compilação

Quando você clica em **"Compilar"**, o sistema executa todas as verificações:
- ✅ **Sucesso:** Código JavaScript gerado e exibido
- ❌ **Erro:** Mensagem de erro com tipo e linha específica

Sempre corrija os erros antes de salvar a atividade para garantir que ela funcionará corretamente durante a execução.

---

## 7. Dúvidas Frequentes (FAQ) e Resolução de Problemas

**P:** O sistema diz *"Erro de Sintaxe"* ao salvar uma atividade.
**R:** Isso significa que o roteiro tem um comando que o computador não entendeu. Verifique se escreveu as palavras-chave corretamente ou use o botão **Compilar** para ver onde está o erro.

**P:** Não consigo conectar o sensor.
**R:** Verifique se o Bluetooth do dispositivo está ligado e se ele está carregado. Vá na aba **Dispositivos** e tente parear novamente.

**P:** Posso usar a plataforma sem internet?
**R:** A versão atual requer conexão para salvar os dados e acessar a inteligência artificial.

**P:** Esqueci minha senha.
**R:** Entre em contato com o administrador do sistema para redefinir suas credenciais (*funcionalidade de "Esqueci minha senha" em desenvolvimento*).

**P:** A atividade não compila e mostra erro semântico.
**R:** Verifique se todas as variáveis foram declaradas antes do uso. Use o botão **"Validar"** para ver detalhes do erro e corrija a linha indicada.

**P:** Não consigo ver os dados dos sensores durante a execução.
**R:** Verifique se a luva está conectada (botão "Conectar Luva" no topo). Se estiver conectada mas não aparecer dados, verifique se o código da atividade utiliza a função `ler_sensor()`.

**P:** Os gráficos de resultados não aparecem.
**R:** Os gráficos só aparecem após a primeira execução completa da atividade. Certifique-se de que a atividade foi executada até o final.

**P:** A conexão Bluetooth cai durante o uso.
**R:** Mantenha a luva próxima ao computador (máximo 10 metros). Evite interferências de outros dispositivos Bluetooth. Se persistir, verifique a bateria da luva (CR2032).

**P:** O código gerado pela IA tem erros.
**R:** Revise o código gerado e use o botão **"Validar"** para identificar erros. Você pode pedir à IA para corrigir: "Corrija os erros neste código" e cole o código.

**P:** Não consigo salvar uma atividade.
**R:** Certifique-se de que o código está validado (sem erros). O botão de salvar só fica habilitado quando o código está correto. Verifique também sua conexão com a internet.

**P:** Os dados de uma sessão não foram salvos.
**R:** Certifique-se de que a atividade foi finalizada completamente (não apenas pausada). Dados são salvos automaticamente ao finalizar a execução.

---

## 8. Cuidados de Uso e Manutenção

Para garantir o bom funcionamento da luva sensorial e prolongar sua vida útil, siga estas recomendações:

### Cuidados com a Luva Sensorial

**Uso Diário:**
- Coloque e retire a luva com cuidado, evitando puxar os fios dos sensores
- Não dobre ou torça a luva excessivamente durante o uso
- Mantenha os sensores limpos e secos

**Armazenamento:**
- Guarde a luva em local seco e arejado
- Evite exposição direta ao sol ou umidade excessiva
- Não coloque objetos pesados sobre a luva

**Limpeza:**
- Use pano úmido (não molhado) para limpar a superfície externa
- **NÃO** lave a luva na máquina ou mergulhe em água
- **NÃO** use produtos químicos agressivos ou álcool diretamente nos sensores
- Se necessário, limpe os sensores com pano seco e macio

### Manutenção da Bateria

**Bateria CR2032:**
- Autonomia estimada: 2-4 horas de uso contínuo
- Quando a bateria estiver fraca, a conexão pode ficar instável
- Para trocar a bateria:
  1. Desligue a luva
  2. Remova cuidadosamente a tampa do compartimento da bateria
  3. Substitua a bateria CR2032 (polaridade correta: lado positivo para cima)
  4. Recoloque a tampa

**Sinais de Bateria Fraca:**
- Conexão Bluetooth instável ou frequentes desconexões
- Dispositivo não aparece na lista de Bluetooth
- LED do ESP32 não acende ao ligar

### Cuidados com os Sensores

**Sensores FSR402:**
- Evite aplicar força excessiva que possa danificar os sensores
- Não exponha os sensores a temperaturas extremas
- Se um sensor parar de funcionar, verifique as conexões dos fios
- Sensores podem precisar de recalibração após uso prolongado

**Calibração:**
- Realize calibração inicial antes do primeiro uso com cada paciente
- Recalibre se notar leituras inconsistentes
- O sistema permite calibração através da interface da IDE

### Manutenção Preventiva

**Verificações Periódicas:**
- Teste a conexão Bluetooth semanalmente
- Verifique o estado físico dos sensores e fios mensalmente
- Substitua a bateria quando necessário (sintomas de bateria fraca)

**Problemas Comuns:**
- **Sensor não responde:** Verifique conexão dos fios, pode ser necessário recalibrar
- **Conexão instável:** Verifique bateria e distância do dispositivo
- **Leituras inconsistentes:** Realize nova calibração

---

## 9. Sugestões de Atividades Terapêuticas

Aqui estão algumas sugestões de atividades que você pode criar usando a plataforma RehabSense:

### Atividades de Preensão de Força (Power Grip)

**Objetivo:** Fortalecimento da preensão palmar completa

**Exemplo de Atividade:**
- 5 repetições de preensão máxima
- Manter por 5 segundos cada repetição
- Descanso de 10 segundos entre repetições
- Ideal para: Pós-operatório de punho, fraqueza muscular geral

### Atividades de Pinça (Pinch Grip)

**Objetivo:** Fortalecimento da pinça entre polegar e indicador

**Exemplo de Atividade:**
- 10 repetições de pinça
- Manter por 3 segundos cada
- Descanso de 5 segundos entre repetições
- Ideal para: Recuperação de lesões nos dedos, artrite reumatoide

### Atividades de Preensão Lateral (Lateral Grip)

**Objetivo:** Fortalecimento da preensão lateral (chave)

**Exemplo de Atividade:**
- 8 repetições de preensão lateral
- Manter por 4 segundos cada
- Alternar entre mão direita e esquerda
- Ideal para: Treino funcional, atividades de vida diária

### Atividades Progressivas

**Objetivo:** Aumento gradual de força ao longo das sessões

**Estrutura Sugerida:**
- Semana 1: 3 repetições, 3 segundos cada
- Semana 2: 5 repetições, 4 segundos cada
- Semana 3: 7 repetições, 5 segundos cada
- Semana 4: 10 repetições, 5 segundos cada

**Como Criar:**
Use o assistente IA: *"Crie uma atividade progressiva de preensão começando com 3 repetições de 3 segundos, aumentando gradualmente"*

### Atividades de Coordenação

**Objetivo:** Melhorar coordenação e controle motor fino

**Exemplo:**
- Sequência de preensões diferentes (força → pinça → lateral)
- Tempo determinado para cada tipo
- Feedback visual dos sensores em tempo real
- Ideal para: AVC, Parkinson, lesões neurológicas

### Atividades de Resistência

**Objetivo:** Aumentar resistência muscular

**Exemplo:**
- Preensão mantida por tempo prolongado (30-60 segundos)
- Múltiplas séries com descanso entre elas
- Monitoramento contínuo da força aplicada
- Ideal para: Atletas, trabalhadores manuais

### Dicas para Criar Atividades Eficazes

1. **Comece Simples:** Crie atividades básicas primeiro e vá aumentando a complexidade
2. **Use a IA:** O assistente IA pode ajudar a criar atividades personalizadas rapidamente
3. **Personalize por Paciente:** Adapte repetições, tempo e força conforme a capacidade individual
4. **Monitore Progresso:** Use os gráficos de resultados para acompanhar evolução
5. **Varie os Exercícios:** Combine diferentes tipos de preensão para treino completo

**Lembre-se:** Sempre adapte as atividades às necessidades e limitações específicas de cada paciente. Consulte a literatura científica e protocolos clínicos para referência.

---

## 10. Privacidade e Segurança

Seus dados e os dos seus pacientes são valiosos.

* **Armazenamento:** Todos os dados clínicos são armazenados de forma segura no banco de dados da instituição.
* **Ética:** Nunca compartilhe sua senha de acesso com outros profissionais.
* **LGPD:** Ao cadastrar observações livres sobre o paciente, evite inserir dados sensíveis desnecessários que não sejam pertinentes ao tratamento fisioterapêutico.
