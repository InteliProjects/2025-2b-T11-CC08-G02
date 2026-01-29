# Arquitetura Final do Sistema - RehabSense

## Sumário

1. [Introdução](#1-introdução)
2. [Visão Geral do Sistema](#2-visão-geral-do-sistema)
3. [Arquitetura de Hardware](#3-arquitetura-de-hardware)
   - 3.1. [Circuito Eletrônico](#31-circuito-eletrônico)
   - 3.2. [Luva Sensorial](#32-luva-sensorial)
   - 3.3. [Diagrama de Blocos](#33-diagrama-de-blocos)
4. [Comunicação e Integração](#4-comunicação-e-integração)
5. [Considerações Técnicas](#5-considerações-técnicas)
6. [Limitações Atuais](#6-limitações-atuais)
7. [Próximos Passos](#7-próximos-passos)

---

## 1. Introdução

Este documento apresenta a arquitetura final do sistema desenvolvido como parte do projeto de pesquisa "RehabSense", uma iniciativa voltada para criar soluções tecnológicas que promovam a inclusão e acessibilidade através de interfaces táteis inovadoras.

O sistema proposto integra hardware embarcado com software especializado, criando uma plataforma que permite a captura e processamento de dados sensoriais táteis para aplicações de acessibilidade e reabilitação fisioterapêutica.

## 2. Visão Geral do Sistema

O sistema é composto por uma arquitetura híbrida que combina:
- **Hardware embarcado**: Dispositivo vestível (luva sensorial) equipado com sensores de pressão
- **Microcontrolador**: ESP32 C3 Super Mini Plus para processamento local e comunicação
- **Sistema back-end**: Responsável pela comunicação com o microcontrolador e gerenciamento de banco de dados
- **Interface de desenvolvimento**: IDE personalizada para configuração e monitoramento
- **Comunicação sem fio**: Protocolo de comunicação entre o dispositivo e a aplicação

Esta arquitetura permite a coleta de dados táteis em tempo real, processamento local dos sinais e transmissão para sistemas de análise e _feedback_.

## 3. Arquitetura de Hardware

### 3.1. Circuito Eletrônico

![Circuito Eletrônico](../assets/arquitetura-sistema/Estrutura%20-%20B.png)

O circuito eletrônico representa o núcleo do sistema de aquisição de dados sensoriais. A arquitetura foi projetada para otimizar a captura de sinais táteis com alta precisão e baixo consumo energético.

#### 3.1.1. Componentes Principais

**Microcontrolador ESP32 C3 Super Mini Plus**
- Processador principal do sistema
- Integra conectividade Wi-Fi e Bluetooth
- Responsável pela aquisição de dados dos sensores
- Executa código embarcado para comunicação com a IDE

**Sensores FSR402 (Force Sensitive Resistor)**
- Quantidade: 5 unidades distribuídas nos dedos
- Função: Detecção de pressão aplicada pelos dedos
- Sensibilidade: Resposta variável à força aplicada
- Posicionamento: Um sensor por dedo (polegar, indicador, médio, anelar, mínimo)

**Resistores de Pull-up (10kΩ)**
- Quantidade: 5 unidades (um para cada sensor FSR402)
- Função: Estabelecer nível lógico definido e melhorar a precisão das leituras
- Configuração: Pull-up para garantir sinal estável quando não há pressão aplicada

**Sistema de Alimentação**
- Bateria CR2032 (3V)
- Solução compacta e leve para aplicação portátil
- Autonomia adequada para sessões de uso prolongado

#### 3.1.2. Arquitetura de Comunicação

O ESP32 C3 executa firmware embarcado responsável por:
- **Aquisição de dados**: Leitura contínua dos sensores FSR402
- **Processamento local**: Filtragem e condicionamento dos sinais
- **Protocolo de comunicação**: Interface com a IDE através de comunicação sem fio via BLE
- **Gerenciamento de energia**: Otimização do consumo para maximizar autonomia

### 3.2. Luva Sensorial

![Luva Sensorial](../assets/arquitetura-sistema/Luva.png)

A luva sensorial constitui a interface física entre o usuário e o sistema de captura de dados. Sua concepção ergonômica garante conforto durante o uso prolongado e precisão na coleta de informações táteis.

#### 3.2.1. Design Ergonômico

**Estrutura Base**
- Material: Tecido flexível e respirável
- Conforto: Construção que permite movimentos naturais dos dedos

**Sistema de Fixação dos Sensores**
- Posicionamento estratégico dos FSR402
- Integração discreta dos componentes eletrônicos
- Acesso facilitado para manutenção e calibração

#### 3.2.2. Distribuição dos Sensores

**Sensores Digitais**
- **Polegar**: Posicionado na região de contato principal
- **Indicador**: Localizado na ponta do dedo para máxima sensibilidade
- **Médio**: Posicionamento otimizado para gestos de precisão
- **Anelar**: Integrado para captura de movimentos auxiliares
- **Mínimo**: Sensor dedicado para movimentos finos

#### 3.2.3. Integração do Circuito

A luva incorpora o circuito eletrônico de forma integrada, garantindo:
- **Mobilidade**: Liberdade de movimento sem interferência dos componentes
- **Durabilidade**: Proteção dos elementos eletrônicos durante o uso
- **Acessibilidade**: Facilidade de colocação e remoção pelo usuário
- **Manutenção**: Acesso simplificado para substituição de componentes

### 3.3. Diagrama de Blocos

![Diagrama de Blocos](../assets/arquitetura-sistema/diagrama%20blocos.png)

O diagrama de blocos apresenta a arquitetura completa do sistema, destacando o **circuito eletrônico** como artefato principal desta etapa do projeto. A representação ilustra o fluxo de dados desde a captura sensorial até a interface com o profissional terapeuta.

#### 3.3.1. Componentes do Circuito (Artefato Principal)

**Bloco Central - ESP32 C3 Super Mini Plus**
- Microcontrolador principal responsável pelo processamento e comunicação
- Integra módulos Wi-Fi e Bluetooth Low Energy nativos
- Executa algoritmos de aquisição e condicionamento de dados
- Gerencia o protocolo de comunicação com a IDE

**Bloco de Sensores - Array FSR402**
- Cinco sensores de força distribuídos na luva (um por dedo)
- Conversão de pressão mecânica em variação de resistência elétrica
- Interface analógica com os pinos ADC do ESP32
- Circuito de condicionamento com resistores pull-up de 10kΩ

**Bloco de Alimentação**
- Bateria CR2032 (3V) para operação autônoma
- Circuito de regulação de tensão integrado ao ESP32
- Sistema de monitoramento de nível de bateria
- Otimização para baixo consumo energético

#### 3.3.2. Fluxo de Comunicação

**Transmissão BLE**
- Protocolo Bluetooth Low Energy para comunicação sem fio
- Taxa de transmissão otimizada para dados sensoriais em tempo real
- Alcance operacional adequado para ambiente terapêutico
- Gerenciamento automático de conexão e reconexão

#### 3.3.3. Interface com Sistemas Externos

**Bloco Aplicação**
- Recepção dos dados sensoriais via biblioteca JavaScript
- Comunicação direta com o ESP32 através de BLE
- Interface para gerenciamento e controle do dispositivo
- Integração com sistema back-end para processamento de dados

**Bloco IDE (Interface de Desenvolvimento)**
- **Programação de exercícios**: Desenvolvimento de rotinas terapêuticas utilizando linguagem personalizada criada especificamente para o projeto
- **Editor de código**: Interface intuitiva para criação e edição de scripts de exercícios personalizados
- **Compilador da linguagem**: Sistema de interpretação e execução da linguagem desenvolvida pela equipe
- Exibição dos dados processados pelo back-end
- Interface gráfica para visualização em tempo real
- Ferramentas de configuração e calibração
- Ambiente de desenvolvimento completo com debugging e testes

**Bloco Banco de Dados**
- Armazenamento persistente dos dados sensoriais coletados
- Histórico de sessões e exercícios realizados pelos pacientes
- Gerenciamento de perfis de usuários e configurações personalizadas

**Bloco Compilador**
- Interpretação e compilação da linguagem personalizada desenvolvida para o projeto
- Conversão de scripts de exercícios em instruções executáveis
- Validação sintática e semântica do código de exercícios
- Otimização de performance para execução em tempo real
- Sistema de tratamento de erros e debugging
- Interface com a IDE para feedback de compilação

#### 3.3.4. Fluxo Operacional

1. **Captura de Dados**: Sensores FSR402 detectam variações de pressão aplicada pelos dedos
2. **Condicionamento**: Circuito de interface converte sinais analógicos em dados digitais
3. **Processamento Local**: ESP32 aplica filtros digitais e algoritmos de pré-processamento
4. **Transmissão**: Dados são empacotados e transmitidos via BLE para a aplicação
5. **Processamento Back-end**: Sistema back-end processa informações e gerencia banco de dados
6. **Visualização**: IDE disponibiliza as informações processadas para interface do terapeuta

Esta arquitetura em blocos demonstra como o **circuito eletrônico embarcado** constitui o núcleo tecnológico do sistema, integrando _hardware_ de captura sensorial, processamento local e comunicação sem fio para criar uma solução completa de acessibilidade tátil.

## 4. Comunicação e Integração

### 4.1. Protocolo de Comunicação BLE

O ESP32 C3 Super Mini Plus implementa comunicação Bluetooth Low Energy (BLE), oferecendo:
- **Baixo consumo energético**: Protocolo otimizado para dispositivos alimentados por bateria
- **Transmissão em tempo real**: Envio contínuo dos dados sensoriais com latência mínima
- **Controle bidirecional**: Recebimento de comandos e configurações da IDE
- **Sincronização**: Garantia de integridade temporal dos dados através de timestamps
- **Recuperação de erros**: Mecanismos de retransmissão e correção automática
- **Alcance adequado**: Comunicação eficiente em ambiente terapêutico (até 10 metros)

### 4.2. Comunicação Aplicação com o ESP32 via BLE

O código embarcado no ESP32 estabelece comunicação BLE com a aplicação através de:
- **Biblioteca JavaScript**: Interface de comunicação implementada em JavaScript para recepção dos dados
- **Monitoramento de status**: Transmissão de informações de bateria e conectividade
- **Integração com back-end**: Dados recebidos são encaminhados para processamento no sistema back-end

## 5. Considerações Técnicas

### 5.1. Precisão e Confiabilidade

- **Taxa de amostragem**: Frequência otimizada para captura de gestos humanos
- **Resolução**: Bits de resolução adequados para discriminação de pressão
- **Filtragem**: Implementação de filtros digitais para redução de ruído
- **Calibração**: Procedimentos de ajuste para diferentes usuários

### 5.2. Eficiência Energética

- **Consumo otimizado**: Algoritmos de baixo consumo no ESP32
- **Modo sleep**: Implementação de estados de baixo consumo
- **Gerenciamento de bateria**: Monitoramento e alerta de nível de carga
- **Autonomia**: Projeto voltado para uso prolongado sem recarga

### 5.3. Escalabilidade

- **Modularidade**: Arquitetura que permite expansão do número de sensores
- **Flexibilidade**: Possibilidade de integração com outros dispositivos
- **Atualizações**: Capacidade de atualização do _firmware_ via IDE
- **Personalização**: Adaptação a diferentes aplicações terapêuticas

---

## 6. Limitações Atuais

Esta seção documenta as limitações conhecidas do sistema RehabSense na versão atual, identificadas durante o desenvolvimento e testes do projeto.

### 6.1. Limitações de Hardware

#### **6.1.1. Sensores FSR402**
- **Resolução Limitada**: Sensores FSR402 possuem resposta não-linear, dificultando calibração precisa para diferentes faixas de força
- **Degradação ao Longo do Tempo**: Sensores podem apresentar drift de valores após uso prolongado, exigindo recalibração periódica
- **Sensibilidade a Temperatura**: Leituras podem variar com mudanças de temperatura ambiente
- **Faixa de Medição**: Limitada a detecção de pressão aplicada, não captura movimento ou posição dos dedos

#### **6.1.2. Microcontrolador ESP32 C3**
- **Processamento Limitado**: Capacidade de processamento restrita para algoritmos complexos de análise em tempo real
- **Memória**: Espaço limitado para armazenamento de dados locais antes da transmissão
- **ADC Resolution**: Resolução de 12 bits pode ser insuficiente para aplicações que requerem maior precisão

#### **6.1.3. Alimentação**
- **Bateria CR2032**: Autonomia limitada para sessões muito prolongadas (estimada em 2-4 horas de uso contínuo)
- **Sem Indicador Visual**: Não há indicador LED de nível de bateria na luva
- **Substituição**: Requer desmontagem parcial para troca de bateria

#### **6.1.4. Luva Sensorial**
- **Tamanhos Únicos**: Atualmente disponível em tamanho único, pode não se adequar a todos os usuários
- **Lavagem Limitada**: Componentes eletrônicos dificultam lavagem completa da luva
- **Durabilidade**: Sensores podem ser danificados com uso intensivo ou manuseio inadequado

### 6.2. Limitações de Comunicação

#### **6.2.1. Bluetooth Low Energy (BLE)**
- **Alcance Limitado**: Alcance efetivo de aproximadamente 10 metros em ambiente ideal, pode reduzir com interferências
- **Latência**: Pequena latência na transmissão de dados (10-50ms) pode afetar aplicações que requerem feedback instantâneo
- **Interferência**: Pode sofrer interferência de outros dispositivos Bluetooth próximos
- **Compatibilidade**: Requer navegadores com suporte a Web Bluetooth API (Chrome, Edge, Opera)

#### **6.2.2. Protocolo de Comunicação**
- **Sem Criptografia End-to-End**: Dados transmitidos via BLE não possuem criptografia adicional além do protocolo padrão
- **Perda de Pacotes**: Em ambientes com muita interferência, pode ocorrer perda ocasional de pacotes de dados
- **Reconexão Manual**: Em caso de desconexão, requer intervenção manual do usuário para reconectar

### 6.3. Limitações de Software

#### **6.3.1. IDE e Compilador**
- **Linguagem Limitada**: Physio Lang possui funcionalidades básicas, não suporta programação orientada a objetos ou módulos
- **Sem Debugging Avançado**: Ferramentas de debugging são limitadas, dificultando identificação de problemas complexos
- **Execução Síncrona**: Algumas operações podem bloquear a interface durante processamento

#### **6.3.2. Processamento de Dados**
- **Análise Básica**: Sistema realiza análises básicas dos dados sensoriais, algoritmos avançados de machine learning não estão implementados
- **Armazenamento**: Dados históricos são armazenados, mas análise temporal avançada é limitada
- **Visualização**: Gráficos e visualizações são básicos, não incluem análises estatísticas avançadas

### 6.4. Limitações de Uso Clínico

#### **6.4.1. Calibração**
- **Calibração Manual**: Requer calibração manual para cada usuário, processo pode ser demorado
- **Sem Calibração Automática**: Sistema não detecta automaticamente quando recalibração é necessária
- **Variação Entre Usuários**: Diferentes tamanhos de mão e força podem afetar precisão das leituras

#### **6.4.2. Aplicações Clínicas**
- **Tipos de Preensão Limitados**: Sistema focado em preensão manual básica, não cobre todos os tipos de preensão clínica
- **Sem Feedback Háptico**: Não fornece feedback tátil ao usuário durante exercícios
- **Validação Clínica**: Sistema ainda não possui validação clínica completa com grandes amostras de pacientes

### 6.5. Limitações de Escalabilidade

#### **6.5.1. Múltiplos Dispositivos**
- **Conexão Individual**: Cada luva requer conexão individual, não há suporte para múltiplos dispositivos simultâneos
- **Sincronização**: Não há mecanismo de sincronização entre múltiplas luvas para exercícios colaborativos

#### **6.5.2. Infraestrutura**
- **Dependência de Backend**: Sistema requer backend ativo para funcionamento completo
- **Sem Modo Offline**: Funcionalidades principais requerem conexão com servidor

---

## 7. Próximos Passos

Esta seção apresenta o roadmap de melhorias e expansões planejadas para o sistema RehabSense, organizadas por prioridade e área de atuação.

### 7.1. Melhorias de Hardware (Curto Prazo)

#### **7.1.1. Sensores**
- [ ] **Adicionar Sensor de Movimento**: Integração de sensores IMU (Inertial Measurement Unit) para captura de movimento e orientação dos dedos
- [ ] **Melhorar Calibração**: Implementar sistema de calibração automática baseado em perfil do usuário
- [ ] **Sensor de Temperatura**: Adicionar sensor de temperatura para compensação de variações ambientais
- [ ] **Múltiplos Tamanhos**: Desenvolver luvas em diferentes tamanhos (P, M, G) para melhor adequação

#### **7.1.2. Alimentação**
- [ ] **Bateria Recarregável**: Substituir CR2032 por bateria LiPo recarregável com porta USB-C
- [ ] **Indicador de Bateria**: Adicionar LED indicador de nível de bateria na luva
- [ ] **Modo Economia**: Implementar modo de economia de energia para sessões longas

#### **7.1.3. Durabilidade**
- [ ] **Proteção IP**: Adicionar proteção contra água e poeira (IP54 ou superior)
- [ ] **Materiais Melhorados**: Utilizar materiais mais duráveis para componentes críticos
- [ ] **Sistema de Fixação**: Melhorar sistema de fixação dos sensores para reduzir desgaste

### 7.2. Melhorias de Comunicação (Médio Prazo)

#### **7.2.1. Protocolo BLE**
- [ ] **Criptografia Adicional**: Implementar criptografia end-to-end para dados sensíveis
- [ ] **Compressão de Dados**: Implementar compressão para reduzir latência e consumo de bateria
- [ ] **Múltiplas Conexões**: Suporte para conexão simultânea de múltiplas luvas
- [ ] **Sincronização Temporal**: Implementar sincronização precisa de timestamps entre dispositivos

#### **7.2.2. Alternativas de Comunicação**
- [ ] **Wi-Fi Direct**: Adicionar suporte para comunicação via Wi-Fi como alternativa ao BLE
- [ ] **Armazenamento Local**: Implementar buffer local para continuidade em caso de desconexão

### 7.3. Melhorias de Software (Médio Prazo)

#### **7.3.1. Linguagem Physio Lang**
- [ ] **Funções Definidas pelo Usuário**: Permitir criação de funções personalizadas
- [ ] **Biblioteca de Funções**: Criar biblioteca padrão com funções comuns de reabilitação
- [ ] **Módulos**: Implementar sistema de módulos para organização de código
- [ ] **Debugging Avançado**: Ferramentas de debugging com breakpoints e step-by-step

#### **7.3.2. IDE**
- [ ] **Modo Offline**: Permitir desenvolvimento básico sem conexão com backend
- [ ] **Templates de Código**: Biblioteca de templates para tipos comuns de exercícios
- [ ] **Visualização 3D**: Visualização 3D da mão com dados dos sensores em tempo real
- [ ] **Análise Estatística**: Ferramentas avançadas de análise estatística dos dados

#### **7.3.3. Processamento de Dados**
- [ ] **Machine Learning**: Implementar algoritmos de ML para análise preditiva de progresso
- [ ] **Reconhecimento de Padrões**: Detecção automática de padrões de movimento
- [ ] **Análise Comparativa**: Comparação automática entre sessões e pacientes

### 7.4. Expansões Clínicas (Longo Prazo)

#### **7.4.1. Tipos de Exercícios**
- [ ] **Mais Tipos de Preensão**: Suporte para todos os tipos de preensão clínica (lateral, pinça, etc.)
- [ ] **Exercícios Coordenados**: Exercícios que envolvem ambas as mãos simultaneamente
- [ ] **Gamificação**: Adicionar elementos de gamificação para aumentar engajamento

#### **7.4.2. Feedback**
- [ ] **Feedback Háptico**: Integração de atuadores vibratórios para feedback tátil
- [ ] **Feedback Visual**: Indicadores LED na luva para feedback imediato
- [ ] **Feedback Sonoro**: Alertas sonoros para marcos de progresso

#### **7.4.3. Validação Clínica**
- [ ] **Estudos Clínicos**: Realizar estudos clínicos com grandes amostras de pacientes
- [ ] **Validação com Terapeutas**: Coleta de feedback de terapeutas para melhorias
- [ ] **Certificação**: Buscar certificações médicas apropriadas (ANVISA, FDA, etc.)

### 7.5. Expansões de Plataforma (Longo Prazo)

#### **7.5.1. Multiplataforma**
- [ ] **Aplicativo Mobile**: Desenvolver aplicativo nativo para iOS e Android
- [ ] **Desktop App**: Versão desktop standalone da IDE
- [ ] **API Pública**: Disponibilizar API pública para integração com outros sistemas

#### **7.5.2. Integrações**
- [ ] **Sistemas de Prontuário Eletrônico**: Integração com sistemas de prontuário existentes
- [ ] **Telemedicina**: Suporte para sessões de reabilitação remota
- [ ] **Exportação de Dados**: Formatos de exportação para análise externa (CSV, JSON, HL7)

### 7.6. Melhorias de Usabilidade (Contínuo)

#### **7.6.1. Interface do Usuário**
- [ ] **Acessibilidade**: Melhorias de acessibilidade para usuários com deficiências visuais
- [ ] **Internacionalização**: Suporte para múltiplos idiomas além do português
- [ ] **Tutoriais Interativos**: Tutoriais passo a passo integrados na IDE

#### **7.6.2. Documentação**
- [ ] **Documentação de API**: Documentação completa da API para desenvolvedores
- [ ] **Guias de Uso**: Guias detalhados para terapeutas e pacientes
- [ ] **Vídeos Tutoriais**: Biblioteca de vídeos tutoriais

### 7.7. Priorização

**Prioridade Alta (0-3 meses):**
- Melhorias de calibração automática
- Bateria recarregável
- Múltiplos tamanhos de luva
- Modo offline básico

**Prioridade Média (3-6 meses):**
- Suporte a múltiplas conexões
- Funções personalizadas na linguagem
- Visualização 3D
- Análise estatística avançada

**Prioridade Baixa (6-12 meses):**
- Machine Learning
- Aplicativo mobile
- Validação clínica completa
- Certificações médicas

---

## Referências

- [Documentação da Linguagem Physio Lang](documentacao-linguagem.md)
- [Documentação do Compilador](documentacao-compilador.md)
- [Documentação da IDE](ide_versao3.md)


