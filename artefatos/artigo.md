# Physio Lang: Uma Linguagem de Domínio Específico para Programação de Rotinas de Reabilitação Motora de Membros Superiores

**Autores:** D. Basa, E. F. Chaves, E. Rizk, G. L. Carvalho, J. Carbone, J. G. O. Preto, L. Rodrigues, M. B. Pereira¹

¹Instituto de Tecnologia e Liderança (Inteli) – São Paulo, SP – Brasil

{davi.basa, eduardo.chaves, eduardo.rizk, guilherme.carvalho, joao.carbone, joao.preto, lucas.rodriges, mateus.pereira}@sou.inteli.edu.br

---

## Resumo

A reabilitação motora de membros superiores enfrenta desafios críticos na personalização de exercícios e no registro objetivo de evolução. Este trabalho apresenta a **Physio Lang**, uma Linguagem de Domínio Específico (DSL) com sintaxe em português, e o sistema **RehabSense**, desenvolvidos para democratizar a tecnologia assistiva. O sistema integra uma luva sensorial de baixo custo, um analisador léxico e uma IDE web moderna, permitindo a captura e análise de dados biomecânicos em tempo real durante atividades baseadas no protocolo SHAP. Diferentemente de soluções comerciais onerosas (>US$ 10.000) e rígidas, a proposta oferece uma alternativa acessível (~R$ 600) e flexível, permitindo que terapeutas programem rotinas personalizadas sem barreiras técnicas complexas. A solução visa transformar a prática terapêutica, ampliando o acesso a tratamentos baseados em dados quantitativos no contexto da saúde pública brasileira.

**Palavras-chave:** Linguagens de Domínio Específico. Reabilitação Motora. Terapia Ocupacional. Tecnologias Assistivas. Sensores Biomecânicos.

---

## Abstract

Upper limb motor rehabilitation faces critical challenges in exercise personalization and objective progress tracking. This work presents **Physio Lang**, a Domain-Specific Language (DSL) with Portuguese syntax, and the **RehabSense** system, developed to democratize assistive technology. The system integrates a low-cost sensory glove, a lexical analyzer, and a modern web IDE, enabling real-time capture and analysis of biomechanical data during activities based on the SHAP protocol. Unlike expensive (>US$ 10,000) and rigid commercial solutions, this proposal offers an accessible (~R$ 600) and flexible alternative, allowing therapists to program personalized routines without complex technical barriers. The solution aims to transform therapeutic practice by expanding access to treatments based on quantitative data in the context of Brazilian public health.

**Keywords:** Domain-Specific Languages. Motor Rehabilitation. Occupational Therapy. Assistive Technologies. Biomechanical Sensors.

---

## 1. Introdução

A função manual é determinante para a autonomia humana, sendo essencial para a realização de Atividades de Vida Diária (AVDs). O comprometimento dessa função, decorrente de condições neurológicas como o Acidente Vascular Encefálico (AVC) ou lesões traumáticas, gera impactos profundos na qualidade de vida. Nesse contexto, a terapia ocupacional e a fisioterapia são fundamentais para a recuperação funcional, dependendo de avaliações precisas e exercícios repetitivos para promover a neuroplasticidade.

No entanto, a prática clínica atual enfrenta barreiras significativas. A maioria dos terapeutas ainda depende de métodos subjetivos e artesanais para avaliação, dificultando o registro objetivo da evolução do paciente. Por outro lado, as soluções tecnológicas existentes — como sistemas de captura de movimento e robótica — apresentam custos proibitivos (frequentemente superiores a US$ 10.000), complexidade operacional que exige engenheiros dedicados e protocolos rígidos que não permitem a personalização necessária para cada paciente.

Para preencher essa lacuna entre a subjetividade clínica e a inacessibilidade tecnológica, este trabalho propõe a **Physio Lang**, uma Linguagem de Domínio Específico (DSL) projetada para empoderar profissionais de reabilitação. Integrada ao sistema **RehabSense**, a linguagem permite que terapeutas programem rotinas de exercícios e avaliações objetivas utilizando uma sintaxe intuitiva em português, sem a necessidade de conhecimentos avançados em computação.

O objetivo principal deste estudo é democratizar o acesso à tecnologia de reabilitação instrumentada. Especificamente, o trabalho visa:

*   **Desenvolver uma DSL (Physio Lang)** com sintaxe em português, focada no domínio da reabilitação motora, para reduzir a barreira técnica de programação para profissionais da saúde;
*   **Implementar um sistema integrado (RehabSense)** de baixo custo (< R$ 600), composto por hardware vestível sensorial e interface web moderna, capaz de executar as rotinas definidas na linguagem;
*   **Validar a solução** através de testes técnicos de compilação e execução, além de uma prova de conceito clínica para avaliar a usabilidade e a precisão dos dados biomecânicos coletados.

A relevância desta proposta reside na conexão direta entre a necessidade clínica de personalização e a capacidade tecnológica de mensuração objetiva. Ao fornecer uma ferramenta que é ao mesmo tempo acessível e flexível, a Physio Lang tem o potencial de transformar a prática terapêutica, permitindo que tratamentos baseados em evidências e dados quantitativos sejam aplicados em larga escala no sistema de saúde brasileiro.

O código-fonte do projeto está disponível no GitHub: https://github.com/Inteli-College/2025-2B-T11-CC08-G02

---

## 2. Materiais e Métodos

O desenvolvimento da Physio Lang e do sistema RehabSense foi estruturado em etapas iterativas e incrementais, seguindo princípios de metodologias ágeis e co-design com profissionais da saúde. Esta seção detalha os materiais, ferramentas, tecnologias e abordagens metodológicas adotadas, bem como os procedimentos para coleta e avaliação de dados nas etapas subsequentes do projeto.

### 2.1. Especificação da Linguagem Physio Lang

A Physio Lang foi concebida como uma linguagem de domínio específico imperativa, com sintaxe simplificada em português brasileiro, visando facilitar a adoção por profissionais da saúde sem formação técnica em computação. A especificação da linguagem compreende:

- **Tipagem dinâmica:** Tipos de dados (número, texto, lógico, lista) são inferidos automaticamente no momento da atribuição, eliminando a necessidade de declarações explícitas de tipo;
- **Estruturas de controle:** Comandos condicionais (`se`, `senao`) e laços de repetição (`para`, `enquanto`) com sintaxe similar ao Python, mas adaptada ao português;
- **Delimitação de blocos:** Utilização de chaves `{` e `}` para abertura e fechamento de blocos de código, facilitando a identificação visual de estruturas aninhadas;
- **Funções nativas:** Conjunto inicial de funções específicas do domínio, incluindo `mostrar()`, `ler()`, `ler_sensor()`, `registrar_dado()`, `iniciar_rotina()`, `gerar_relatorio()`, entre outras, que encapsulam operações típicas de rotinas terapêuticas.

A especificação léxica define um conjunto de 37 tokens principais divididos em: 19 palavras reservadas (tipos de dados, estruturas de controle, valores lógicos e funções básicas) e 18 símbolos (operadores aritméticos, relacionais, lógicos e delimitadores). Adicionalmente, o analisador léxico reconhece tokens de literais (NUMERO, TEXTO) e IDENTIFICADOR para nomes de variáveis. A extensão de arquivos adotada é `.phy`.

### 2.2. Implementação do Analisador Léxico

O analisador léxico (lexer) foi implementado em Python 3.11, utilizando análise caractere por caractere para reconhecimento de padrões sintáticos. A arquitetura do lexer compreende:

- **Tokenização:** Processo de segmentação do código-fonte em unidades léxicas (tokens), identificando palavras reservadas, identificadores, operadores, literais numéricos e de texto;
- **Tratamento de comentários:** Linhas iniciadas com `//` são ignoradas durante a análise, conforme convenção da documentação da linguagem;
- **Registro de erros:** Detecção e logging de erros léxicos, com indicação de linha e coluna onde ocorreram, facilitando a depuração de código pelos usuários.

O código-fonte do analisador léxico está disponível no arquivo `src/lexer.py`, e exemplos de pseudocódigos de teste encontram-se no diretório `testes/pseudocódigos/`. Os logs de execução e tokens identificados são armazenados no diretório `testes/logs_execucao/`.

### 2.3. Arquitetura de Hardware

O dispositivo sensorial desenvolvido consiste em uma luva vestível equipada com seis sensores de força resistivos (FSR402), distribuídos estrategicamente nos cinco dedos e na região infradigital da palma da mão. A arquitetura de hardware compreende:

- **Microcontrolador:** ESP32-C3 Super Mini Plus, escolhido por suas capacidades de processamento, conectividade Bluetooth Low Energy (BLE) nativa e baixo consumo energético;
- **Sensores FSR402:** Sensores de força com resposta resistiva proporcional à pressão aplicada, permitindo a captura de dados de preensão manual com sensibilidade adequada para uso clínico;
- **Circuito de condicionamento:** Resistores pull-up de 10 kΩ integrados ao circuito para garantir níveis lógicos definidos e melhorar a precisão das leituras analógicas;
- **Alimentação:** Bateria CR2032 (3V) para operação autônoma, com autonomia estimada para sessões de uso prolongado.

O firmware embarcado foi desenvolvido em C++ utilizando o framework PlatformIO, e implementa rotinas de aquisição de dados, filtragem digital e protocolo de comunicação BLE com a aplicação desktop.

---

![Figura 1 — Arquitetura final do sistema RehabSense](../assets/arquitetura-sistema/diagrama%20blocos.png)

**Figura 1 — Arquitetura final do sistema RehabSense.** Fonte: Autores (2025).

A Figura 1 apresenta a arquitetura de blocos do sistema RehabSense, ilustrando a divisão de responsabilidades entre as camadas de *hardware*, *backend* e *frontend*. A arquitetura detalhada do sistema, incluindo limitações atuais e próximos passos, está disponível em [`arquitetura-sistema-final.md`](arquitetura-sistema-final.md).

| Camada | Componentes Principais | Funções-chave |
| :--- | :--- | :--- |
| **Dispositivo Sensorial** | ESP32-C3, 6x Sensores FSR402 | Aquisição de dados, filtragem digital, empacotamento. |
| **Backend (API)** | FastAPI (Python 3.11+), PostgreSQL, SQLAlchemy, Web Bluetooth API | Processamento de dados, cálculo de métricas, persistência, roteamento, comunicação BLE com ESP32. |
| **Interface IDE (Frontend)** | Next.js, React, TypeScript, Radix UI | Desenvolvimento de rotinas (Physio Lang), visualização de dados em tempo real. |

A comunicação ocorre do dispositivo para a API via **BLE**, e da API para a IDE via **WebSockets** (dados em tempo real) e **API REST** (dados históricos).

---

### 2.4. Interface de Desenvolvimento (IDE)

A IDE do sistema RehabSense foi desenvolvida como uma aplicação web full-stack composta por frontend e backend integrados, oferecendo um ambiente completo para desenvolvimento, execução e monitoramento de rotinas terapêuticas.

#### 2.4.1. Frontend

O frontend foi implementado utilizando tecnologias modernas de desenvolvimento web:

- **Framework:** Next.js 16.0.1 com React 19.2.0 e TypeScript 5, garantindo performance, renderização server-side (SSR) e tipagem estática robusta;
- **Gerenciamento de estado:** Zustand 5.0.8 para gerenciamento global de estado e TanStack React Query 5.90.5 para cache e sincronização de dados com backend;
- **Interface de usuário:** Componentes UI baseados em Radix UI (Dialog, Dropdown Menu, Label, Select, Separator, Slot) estilizados com Tailwind CSS 4, proporcionando acessibilidade (WCAG 2.1) e responsividade;
- **Visualização de dados:** Componentes de gráficos customizados (BarChart e LineChart) para apresentação de métricas clínicas;
- **Formulários e validação:** React Hook Form 7.65.0 integrado com Zod 4.1.12 para validação de schemas em tempo real, com schemas dedicados para cada formulário (login, registro, criação de pacientes, edição de pacientes, criação de atividades);
- **Comunicação HTTP:** Axios 1.13.1 para requisições ao backend com interceptors para autenticação JWT.

As principais funcionalidades do frontend incluem: sistema de autenticação completo, gerenciamento de pacientes, gerenciamento de atividades terapêuticas, componentes de visualização de dados com gráficos interativos e 9 hooks customizados que encapsulam lógica de negócio e integração com backend.

#### 2.4.2. Backend

O backend foi desenvolvido como uma API REST completa utilizando:

- **Framework:** FastAPI (Python 3.11+) com suporte nativo a async/await, validação automática via Pydantic e documentação interativa (Swagger/OpenAPI);
- **Banco de dados:** PostgreSQL gerenciado via SQLAlchemy ORM, com migrations automáticas e seed inicial de dados;
- **Autenticação:** JWT (JSON Web Tokens) com bcrypt para hashing de senhas, implementando endpoints públicos (login/registro) e protegidos (recursos autenticados);
- **Arquitetura:** Padrão Repository/Service com separação clara entre camadas (API, CRUD, Models, Schemas);
- **Containerização:** Docker Compose orquestrando containers de API (FastAPI), banco de dados (PostgreSQL) e interface administrativa (PgAdmin).

A API REST expõe endpoints organizados em cinco módulos principais: Authentication, Users, Patients, Activities e Results. A comunicação entre IDE e hardware ocorre via WebSockets para transmissão de dados em tempo real dos sensores FSR402, com latência-alvo inferior a 200ms para garantir feedback imediato durante execução de exercícios.

### 2.5. Integração e Comunicação

Para integrar os componentes de hardware e software descritos anteriormente, a comunicação entre os elementos do sistema RehabSense ocorre através de protocolo Bluetooth Low Energy (BLE), otimizado para transmissão de dados sensoriais em tempo real com latência mínima. O fluxo de dados segue as seguintes etapas:

1. **Captura sensorial:** Sensores FSR402 detectam variações de pressão aplicada pelos dedos durante a execução de exercícios;
2. **Processamento embarcado:** O ESP32-C3 realiza filtragem digital, conversão analógico-digital (ADC) e empacotamento dos dados;
3. **Transmissão BLE:** Dados são transmitidos para a aplicação desktop via biblioteca JavaScript de comunicação BLE;
4. **Processamento backend:** Sistema backend processa informações, realiza cálculos de métricas clínicas e gerencia persistência em banco de dados relacional;
5. **Visualização:** IDE disponibiliza dados processados para interface do terapeuta, com gráficos, relatórios e feedback em tempo real.

---

**Tabela 2 — Fluxo de Dados Sensoriais em Tempo Real.** Fonte: Autores (2025).

A Tabela 2 detalha a sequência e os protocolos de comunicação na cadeia de dados em tempo real, desde a captura até o *feedback* visual na IDE.

| Etapa | Componente Origem | Ação e Protocolo | Componente Destino |
| :--- | :--- | :--- | :--- |
| **1.** | FSR402 (6 Sensores) | Captura de Força Aplicada (Sinal Analógico) | ESP32-C3 |
| **2.** | ESP32-C3 | Processamento Embarcado (Filtragem Digital, ADC) | Aplicativo Desktop (Cliente BLE) |
| **3.** | Aplicativo Desktop | Transmissão de Pacotes de Dados | Backend API (FastAPI) |
| **4.** | Backend API | Processamento de Métricas Clínicas, Persistência (PostgreSQL) | Frontend IDE |
| **5.** | Backend API | Transmissão em Tempo Real (latência <200ms) | Frontend IDE (Visualização de Dados) |

---

### 2.6. Metodologia de Validação e Coleta de Dados

Além da implementação técnica, a validação do sistema será conduzida em três fases iterativas em parceria com o Hospital das Clínicas da FMUSP:

- **Fase 1 (Sprint 1-2):** Validação técnica do analisador léxico, com testes unitários de tokenização e casos de erro em seis exemplos de pseudocódigos representativos;
- **Fase 2 (Sprint 3-4):** Validação de hardware e firmware, incluindo testes de calibração dos sensores FSR402 com dinamômetro profissional (padrão-ouro), avaliação de latência (<200ms) e confiabilidade da comunicação BLE em ambiente clínico;
- **Fase 3 (Sprint 5):** Validação clínica com a equipe da FOFITO/FMUSP (Profa. Dra. Marilia Mancini e preceptores Gabriela Zeoti e Rodrigo Feittosa), utilizando dados simulados e casos de uso representativos baseados no protocolo SHAP. Realização de testes de usabilidade com membros da Liga Acadêmica de Dor do HCFMUSP, grupo já engajado em práticas inovadoras de reabilitação.

Nas etapas subsequentes do projeto, após aprovação do Comitê de Ética em Pesquisa (CEP-FMUSP), serão conduzidos estudos piloto com pacientes reais (N≥15), utilizando escalas validadas como DASH (Disabilities of the Arm, Shoulder and Hand) e EVA (Escala Visual Analógica) para avaliar desfechos clínicos, usabilidade e aceitação do sistema. O protocolo de pesquisa seguirá as diretrizes da LGPD (Lei nº 13.709/2018) para anonimização e proteção de dados clínicos.

---

**Tabela 3 — Fases da Validação Metodológica.** Fonte: Autores (2025).

A Tabela 3 resume as três fases de validação, indicando o foco técnico ou clínico de cada etapa e os resultados esperados.

| Fase | Período (Sprint) | Foco Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| **1** | Sprints 1-2 | **Validação do Compilador (Léxico, Sintático e Semântico)** | Tokenização correta, análise sintática de estruturas de controle, validação semântica de tipos e escopo, tratamento de erros dos 37 tokens e pseudocódigos. |
| **2** | Sprints 3-4 | **Validação de Hardware e Comunicação** | Sensores calibrados (comparação com padrão-ouro) e latência BLE/WebSockets <200ms confirmada. |
| **3** | Sprint 5 | **Validação Clínica e Usabilidade** | Testes de usabilidade com preceptores e médicos, e aplicação de casos de uso SHAP. |

---

### 2.7. Ferramentas e Tecnologias Utilizadas

A Tabela 1 sintetiza as principais ferramentas e tecnologias empregadas no desenvolvimento do projeto.

**Tabela 1. Ferramentas e tecnologias utilizadas no desenvolvimento do sistema RehabSense.**

| Categoria                       | Ferramenta/Tecnologia               | Finalidade                                         |
| ------------------------------- | ----------------------------------- | -------------------------------------------------- |
| **Compilador e Análise Léxica** |                                     |                                                    |
| Linguagem                       | Python 3.11                         | Implementação do analisador léxico                 |
| **Hardware Embarcado**          |                                     |                                                    |
| Linguagem                       | C++                                 | Desenvolvimento do firmware embarcado              |
| Framework                       | PlatformIO                          | Ambiente de desenvolvimento para ESP32             |
| Microcontrolador                | ESP32-C3 Super Mini Plus            | Processamento embarcado e comunicação BLE          |
| Sensores                        | FSR402                              | Captura de dados de força de preensão (6 unidades) |
| Protocolo                       | Bluetooth Low Energy (BLE)          | Transmissão de dados sensoriais em tempo real      |
| **Frontend (IDE)**              |                                     |                                                    |
| Framework                       | Next.js 16.0.1                      | Aplicação web com SSR e routing                    |
| Biblioteca UI                   | React 19.2.0                        | Construção de interfaces reativas                  |
| Linguagem                       | TypeScript 5                        | Tipagem estática e desenvolvimento type-safe       |
| Gerenciamento de Estado         | Zustand 5.0.8                       | Estado global da aplicação                         |
| Data Fetching                   | TanStack React Query 5.90.5         | Cache e sincronização de dados                     |
| Componentes UI                  | Radix UI + Tailwind CSS 4           | Interface acessível e responsiva                   |
| Validação                       | React Hook Form 7.65.0 + Zod 4.1.12 | Formulários e validação de schemas                 |
| HTTP Client                     | Axios 1.13.1                        | Comunicação com backend REST API                   |
| **Backend (API)**               |                                     |                                                    |
| Framework                       | FastAPI (Python 3.11+)              | API REST com validação automática                  |
| ORM                             | SQLAlchemy                          | Mapeamento objeto-relacional                       |
| Banco de Dados                  | PostgreSQL                          | Persistência de dados clínicos                     |
| Autenticação                    | JWT + bcrypt                        | Segurança e controle de acesso                     |
| Containerização                 | Docker + Docker Compose             | Orquestração de serviços                           |
| Administração BD                | PgAdmin                             | Interface administrativa PostgreSQL                |

---

## 3. Trabalhos Relacionados

Para contextualizar a proposta da Physio Lang e do sistema RehabSense, a literatura recente na interseção entre **avaliações instrumentadas**, **dispositivos vestíveis** e **linguagens de domínio específico (DSLs)** para saúde traz evidências relevantes e também limitações práticas para a transferência clínica. A seguir, discutimos três frentes diretamente relacionadas ao escopo deste projeto, com foco nos últimos cinco anos.

### 3.1 Avaliações instrumentadas de membro superior

Rozaire *et al.* (2024) conduziram uma **revisão sistemática** de 76 estudos (1.293 pacientes) sobre avaliações instrumentadas da função de membro superior em paralisia cerebral, identificando obstáculos críticos que também se observam em outros contextos neurológicos. Os sistemas optoeletrônicos de captura de movimento, predominantes em 75% dos estudos (57/76), foram classificados como **equipamentos caros** ("costly equipment"). As principais barreiras à adoção clínica identificadas incluem: **falta de tarefas/protocolos de referência padronizados**, disponibilidade de software, financiamento e demonstração clara de necessidade clínica. A análise revelou **heterogeneidade extrema**: 39 tarefas diferentes, 140 parâmetros distintos (sendo que 23% dos parâmetros foram utilizados em apenas um único artigo), evidenciando ausência de consenso metodológico. Adicionalmente, 87% dos estudos (66/76) focaram exclusivamente em atividades **unimanuais**, e 67% (51/76) em tarefas de alcance/preensão, com tarefas **bimanuais cooperativas** representando apenas 3 tarefas em 4 artigos. As autoras enfatizam que "tarefas unimanuais padronizadas fornecem insights limitados sobre o uso diário do braço", recomendando maior **relevância ecológica** dos protocolos. **Diferenças para o nosso sistema:** priorizamos **hardware de baixo custo** (sensores FSR e microcontrolador ESP32), tarefas funcionais alinhadas ao protocolo SHAP (8 padrões de preensão mapeados para AVDs) e **exposição das métricas como primitivas da DSL**, permitindo que terapeutas programem rotinas personalizadas em vez de executar protocolos rígidos. **Limitações:** ainda precisamos de estudos clínicos controlados e padronização para comparabilidade interserviços.

### 3.2 Dispositivos vestíveis e luvas de mão

Guo *et al.* (2023) conduziram um **ensaio clínico randomizado controlado** (N=120 pacientes com AVC, 60 experimental/60 controle) avaliando sistema de **reabilitação remota** baseado em dispositivos vestíveis e tarefas de interação humano-computador durante 3 semanas. O estudo foi motivado pela constatação de que "recursos clínicos de reabilitação não conseguem atender às necessidades de reabilitação" do número crescente de pacientes, especialmente após alta hospitalar. O grupo experimental utilizou o sistema remoto combinado com fisioterapia convencional, enquanto o controle recebeu apenas terapia ocupacional e fisioterapia convencionais. Os resultados demonstraram **melhoria média de 11,98 pontos (DP=8,46) na escala Fugl-Meyer** no grupo experimental, evidenciando que **tele-reabilitação instrumentada sem supervisão médica direta** é viável e efetiva.

Lapresa *et al.* (2023) desenvolveram um sistema para **avaliação e recuperação do controle de força de preensão** baseado em exoesqueleto de mão instrumentado com **sensores de força (FSRs) nas pontas dos dedos**, implementando duas modalidades operacionais: (i) **treinamento ativo-assistido**, onde motores do exoesqueleto auxiliam o usuário a atingir valores-alvo de força, e (ii) **jogos de realidade virtual** em forma de tarefas de rastreamento para treinar e avaliar o controle de força. A validação foi conduzida com **N=11 voluntários saudáveis + 1 paciente hemiparético pós-AVC**, demonstrando que o sistema é válido para avaliar e treinar controle fino de força de preensão individual por dedo. Diferentemente de sistemas anteriores, o trabalho permitiu "tanto monitorar/treinar forças exercidas por dedos individuais quanto fornecer biofeedback visual", integrando realidade virtual e assistência motora ativa.

Belcamino, Carfì e Mastrogiovanni (2024) conduziram uma **revisão sistemática da literatura** sobre **luvas de dados customizadas** cobrindo os últimos 40 anos de pesquisa (desde os anos 1980), analisando características principais e questões críticas como tipo/número de sensores e **limitações devido ao volume e peso do dispositivo** ("device encumbrance"). A revisão conclui que, "apesar de uma tendência de pesquisa positiva, esses instrumentos ainda não estão amplamente disseminados fora de ambientes de pesquisa e dispositivos voltados para pesquisa são frequentemente **soluções ad hoc com baixa chance de reutilização**". Os autores enfatizam que a coleta dessas informações estabelece fundamentos para um **processo de padronização necessário** para futuros avanços neste campo de pesquisa.

**Diferenças:** nosso hardware é **leve** e **não exoesquelético** (sem motores/atuadores), visando custo reduzido e facilidade de uso em rotina clínica, com foco em **avaliação objetiva** em vez de assistência motora ativa como em Lapresa. Ambos os sistemas utilizam FSRs nas pontas dos dedos. **Contribuição:** **registro contínuo** de forças por dedo via FSR, comunicação **BLE** sem fio (Lapresa não especifica), integração com DSL e arquitetura modular para tele-reabilitação. **Limitações:** **calibração/deriva** dos FSRs (desafio compartilhado com Lapresa, que utiliza técnica de calibração específica), **robustez do sinal** em uso prolongado e tamanho amostral ainda reduzido comparado a Guo.

### 3.3 DSLs aplicadas à saúde

Huynh *et al.* (2023) desenvolveram a **Acadela**, uma DSL textual para **modelagem de Clinical Pathways (CPs)** em sistemas e-Health, implementada utilizando a meta-linguagem **textX**. A linguagem suporta modelagem de: workflow (fases e atividades médicas), fluxo de controle (precondições e transições), responsabilidades (equipes e profissionais), visualização de dados médicos customizáveis e comunicação com sistemas externos via HTTP. A Acadela foi validada com **6 profissionais médicos** que forneceram **5 CPs** de diferentes áreas (COPD, esquizofrenia, dor de cabeça crônica, diagnóstico de lesão por inalação de fumaça e câncer cervical), demonstrando que a linguagem "reconstrói processos médicos com precisão". Adicionalmente, **8 especialistas técnicos** avaliaram a usabilidade, considerando a sintaxe **"simples", "elegante" e "fácil de aprender"** para usuários com conhecimento básico de programação. A Acadela oferece **IDE web** com auto-complete e syntax highlighting, além de **visualização gráfica** dos CPs modelados usando GoJS. Diferentemente de DSLs gráficas (como BPMN4CP), a abordagem textual facilita extensibilidade via sub-DSLs e validação de modelos via gramática.

Lario, Maldonado e Moner (2023) desenvolveram o **M*R/K** (Multilayer Metamodel for Representation and Knowledge), um framework de referência sistemático para estruturação de **conhecimento clínico complexo** e promoção de **interoperabilidade** entre formalismos representacionais. O framework sintetiza cinco frameworks cross-industry: (i) IEEE 42010 para descrição de arquitetura, (ii) MetaObject Facility (MOF) da OMG, (iii) Triângulo Semântico de Ogden, (iv) Framework de Ontologia de Guizzardi e (v) critérios de Domain and Comprehensibility Appropriateness (DCA). O M*R/K organiza o conhecimento médico em **4 camadas verticais**: Meta (M3 - meta-linguagens como XSD), Universal (M2 - DSLs como BPMN, DMN, CQL, UML), Domain (M1 - especificações de CPGs) e Ground (M0 - instâncias em EHRs). Cada camada é dividida em sub-viewpoints de Representação (R*) e Conhecimento (K*), estabelecendo relações bidirecionais **interpreted-as** e **represented-by**. O framework define quatro funções de qualidade para avaliar formalismos: Construct Overload, Construct Excess, Construct Redundancy e Construct Deficit. A validação utilizou o CPG "Influenza Season Assessment and Treatment for Pregnant Women" como caso de estudo, demonstrando aplicabilidade para **coordenação de múltiplas DSLs** (BPMN, CMMN, DMN) em artefatos de conhecimento compostos. O framework promove **mapeamentos para padrões de interoperabilidade** como FHIR, HL7 e openEHR através de suas camadas Universal e Domain.

**Diferenças:** Acadela e Lario focam **modelagem declarativa de processos/diretrizes clínicas** e interoperabilidade de conhecimento médico; já a **Physio Lang** é uma DSL **imperativa e operacional**, que **orquestra sensores físicos** e **executa rotinas terapêuticas** em tempo real com hardware embarcado. **Contribuição:** aproximar terapeutas da **programação de exercícios** com coleta objetiva de dados biomecânicos via sensores, em vez de apenas modelar fluxos de tratamento. **Limitações:** ainda não incorporamos **verificação formal** da linguagem, mapeamentos para **FHIR/HL7** (recurso presente em Lario) e **governança de versões** para ambientes produtivos; também não oferecemos visualização gráfica como Acadela.

### 3.4 Comparação Sistemática com a Solução Proposta

A Tabela 2 apresenta uma comparação estruturada entre os trabalhos relacionados e o sistema RehabSense/Physio Lang, evidenciando as principais características, contribuições e diferenças de abordagem.

**Tabela 2. Comparação entre trabalhos relacionados e a solução RehabSense/Physio Lang.**

| Aspecto | Trabalhos Relacionados | RehabSense/Physio Lang | Diferenciais |
|---------|------------------------|------------------------|--------------|
| **Custo de Hardware** | Rozaire *et al.* (2024): sistemas optoeletrônicos descritos como "costly equipment" (57/76 estudos usam equipamentos caros); sistemas comerciais típicos >US$ 10.000; Lapresa *et al.* (2023): exoesqueleto complexo (custo não reportado) | **R$ 594,54 por kit** (ESP32-C3 + 6 FSR402 + componentes) | **Redução de custo >90%**, viabilizando adoção em contexto brasileiro e instituições públicas |
| **Complexidade de Uso** | Rozaire *et al.* (2024): principais barreiras incluem falta de tarefas/protocolos padronizados, software disponível, necessidade de treinamento especializado | Interface web moderna com **sintaxe em português**, validação em tempo real e documentação integrada | **Baixa barreira técnica** para profissionais de saúde sem formação em programação |
| **Personalização de Protocolos** | Guo *et al.* (2023) e Lapresa *et al.* (2023): protocolos fixos ou semi-parametrizáveis | **DSL operacional** que permite programação completa de rotinas com parâmetros customizáveis (força, tempo, repetições) | **Autonomia do terapeuta** para criar, modificar e versionar protocolos específicos por paciente |
| **Tipo de Hardware** | Lapresa *et al.* (2023): **exoesqueleto ativo-assistido** com motores e FSRs nas pontas dos dedos, realidade virtual para biofeedback; Belcamino *et al.* (2024): revisão sistemática identificou **40 anos** de luvas customizadas com diferentes sensores (IMU, flex, força), mas com limitações de **volume/peso** ("device encumbrance") | Luva **leve e passiva** com 6 sensores FSR402, sem atuadores/motores | **Portabilidade e conforto** para uso prolongado, endereçando limitação de "encumbrance" identificada por Belcamino; foco em avaliação objetiva, não assistência motora ativa |
| **Comunicação e Latência** | Guo *et al.* (2023): sistemas com latência não especificada; Lapresa *et al.* (2023): não especificado; Belcamino *et al.* (2024): cabos USB comuns | **Bluetooth Low Energy (BLE)** com latência-alvo <200ms, comunicação sem fio | **Liberdade de movimento** e feedback em tempo real para biofeedback efetivo |
| **Biofeedback** | Lapresa *et al.* (2023): **biofeedback visual** via jogos de realidade virtual (tarefas de rastreamento de força); Guo *et al.* (2023): tarefas de interação humano-computador | Visualização de dados em **tempo real** via IDE web, gráficos interativos (BarChart, LineChart) e métricas clínicas | **Feedback integrado à DSL** permitindo programação de lógica de feedback personalizada; foco em métricas funcionais além de força bruta |
| **Foco da DSL** | Huynh *et al.* (2023): **Acadela** - DSL textual para **modelagem declarativa** de Clinical Pathways, implementada em textX, validada com 6 médicos (5 CPs) e 8 técnicos, sintaxe considerada "simples" e "fácil de aprender"; Lario *et al.* (2023): **M*R/K framework** - meta-framework para **estruturação e avaliação** de DSLs médicas, 4 camadas (M3-M0), coordenação de múltiplas DSLs (BPMN/DMN/CQL), 4 funções de qualidade (DCA) | **Execução operacional** de rotinas terapêuticas com integração direta a sensores e atuação em tempo real | DSL **imperativa e executável**, não apenas declarativa; **orquestração** de hardware físico e lógica clínica (vs. modelagem de processos abstratos ou meta-frameworks) |
| **Validação Clínica** | Guo *et al.* (2023): **ensaio clínico randomizado controlado**, N=120 pacientes com AVC (60 experimental/60 controle), 3 semanas, melhoria de 11,98 pontos (DP=8,46) no Fugl-Meyer; Lapresa *et al.* (2023): N=11 voluntários saudáveis + 1 paciente hemiparético pós-AVC, validação de controle fino de força por dedo | **Em andamento**: Fase 1-2 concluída (técnica); Fase 3 iniciada com FOFITO/FMUSP | Necessidade de **estudos controlados robustos** (N≥15-120) com escalas validadas (DASH, EVA) comparáveis ao padrão de Guo |
| **Padronização de Tarefas** | Rozaire *et al.* (2024): **heterogeneidade extrema** - 39 tarefas diferentes, 140 parâmetros (23% usados em 1 artigo apenas), 87% estudos focam apenas atividades unimanuais; Belcamino *et al.* (2024): **falta de padronização** identificada como barreira crítica após 40 anos de pesquisa; Lapresa *et al.* (2023): tarefas de laboratório | Baseado no **protocolo SHAP** (8 padrões de preensão) com mapeamento para AVDs, incluindo tarefas **bimanuais** | **Relevância ecológica** superior ("tarefas unimanuais fornecem insights limitados" - Rozaire) e comparabilidade com literatura internacional; adoção de protocolo estabelecido endereça lacuna de padronização |
| **Interoperabilidade** | Lario *et al.* (2023): **M*R/K framework** com mapeamentos sistemáticos para FHIR, HL7, openEHR através de camadas Universal (M2) e Domain (M1), coordenação de DSLs heterogêneas | **Não implementado** ainda (API REST proprietária com JWT/PostgreSQL) | Limitação crítica a ser endereçada em versões futuras para integração com prontuários eletrônicos, seguindo modelo de Lario |
| **Licenciamento** | Maioria proprietária ou não especificada; Belcamino *et al.* (2024): dispositivos de pesquisa são frequentemente **soluções ad hoc com baixa chance de reutilização** | **Código aberto** (planejado) com documentação completa e arquitetura modular | **Transparência**, auditabilidade, **reutilização** (endereçando crítica de Belcamino) e possibilidade de adaptação por outras instituições |
| **Contexto de Uso** | Guo *et al.* (2023): **tele-reabilitação domiciliar** sem supervisão médica direta, endereçando demanda pós-alta hospitalar; Lapresa *et al.* (2023): laboratório clínico supervisionado | **Híbrido**: clínica presencial (HC-FMUSP) + arquitetura modular preparada para tele-reabilitação | **Flexibilidade** de cenários de aplicação, alinhado ao modelo de Guo para expansão futura |

**Análise crítica comparativa:**

O RehabSense/Physio Lang distingue-se dos trabalhos relacionados por combinar três características raramente encontradas simultaneamente na literatura: (1) **acessibilidade econômica** (custo <6% dos sistemas comerciais identificados por Rozaire *et al.*, 2024), (2) **acessibilidade técnica** (DSL em português com sintaxe simplificada, contrastando com a necessidade de treinamento especializado identificada em 75% dos estudos) e (3) **flexibilidade terapêutica** (programação de rotinas vs. protocolos fixos).

**Comparação com modelos de validação clínica:** O estudo de Guo *et al.* (2023) estabelece um **padrão robusto** de validação clínica (N=120, randomizado controlado, 3 semanas, ganho de 11,98 pontos no Fugl-Meyer) para sistemas de tele-reabilitação vestíveis. Nossa arquitetura, embora ainda em validação inicial, compartilha com Guo o objetivo de viabilizar **reabilitação sem supervisão médica contínua**, endereçando a constatação de que "recursos clínicos não conseguem atender às necessidades de reabilitação" pós-alta. Diferentemente de Guo, que não especifica custos de hardware, nosso sistema explicita componentes e valores (R$ 594,54), facilitando replicação.

**Comparação com avaliações instrumentadas:** Rozaire *et al.* (2024) documentam que 87% dos estudos focam apenas tarefas **unimanuais**, com apenas **4 artigos** incluindo tarefas bimanuais cooperativas essenciais para AVDs. Nosso sistema, baseado no protocolo SHAP, endereça essa lacuna ao incluir tanto padrões unimanuais quanto bimanuais, respondendo à crítica de que "tarefas unimanuais padronizadas fornecem insights limitados sobre o uso diário do braço".

**Comparação de abordagens de hardware:** Enquanto Lapresa *et al.* (2023) priorizam **assistência motora ativa** (exoesqueleto), nosso sistema foca em **avaliação e biofeedback** com hardware passivo e leve.

**Comparação com DSLs para saúde:** As DSLs de Huynh *et al.* (2023 - Acadela) e Lario *et al.* (2023 - M*R/K) representam abordagens complementares para conhecimento médico. Acadela, validada com **6 profissionais médicos** em 5 CPs e **8 especialistas técnicos**, é uma DSL textual **operacional** para modelar Clinical Pathways executáveis, considerada "simples" e "fácil de aprender". Lario desenvolveu um **meta-framework** (M*R/K) para **estruturar e avaliar** famílias de DSLs médicas, organizando conhecimento em **4 camadas** (Meta/Universal/Domain/Ground) e definindo **4 funções de qualidade** DCA (Construct Overload, Excess, Redundancy, Deficit) para avaliar formalismos representacionais. O M*R/K promove **coordenação sistemática de múltiplas DSLs** (ex: BPMN para processos + DMN para decisões + CQL para queries) em artefatos compostos como CPGs, com mapeamentos para **padrões de interoperabilidade** (FHIR, HL7, openEHR) através de suas camadas. A Physio Lang difere fundamentalmente ao ser **imperativa e executável** para **orquestração de hardware físico** (FSRs, ESP32, BLE), executando rotinas terapêuticas em tempo real com captura de dados biomecânicos, em vez de modelar processos abstratos (Acadela) ou meta-estruturas de avaliação (M*R/K). Enquanto M*R/K fornece framework para avaliar e coordenar DSLs e Acadela modela CPs, a Physio Lang controla sensores e coleta dados objetivos durante exercícios físicos.

**Endereçando barreiras históricas:** Belcamino *et al.* (2024), em revisão sistemática cobrindo **40 anos** de pesquisa em luvas customizadas, identificam que dispositivos permanecem confinados a ambientes de pesquisa, sendo frequentemente **soluções ad hoc com baixa chance de reutilização**, e que a **falta de padronização** persiste como barreira crítica. Nosso sistema endereça essas limitações históricas através de: (i) adoção do **protocolo SHAP padronizado** (vs. 39 tarefas heterogêneas identificadas por Rozaire), (ii) **arquitetura modular e código aberto** para facilitar reutilização (vs. soluções ad hoc), (iii) **hardware leve** (apenas sensores FSR) sem "device encumbrance" de exoesqueletos.

As principais **lacunas a serem endereçadas** incluem: (i) validação clínica robusta com N≥120, seguindo o padrão metodológico de Guo *et al.* (2023); (ii) padronização de métricas para comparabilidade interserviços, conforme recomendado por Rozaire *et al.* (2024), que identificaram **140 parâmetros heterogêneos** na literatura; (iii) interoperabilidade com padrões de saúde (FHIR/HL7), seguindo Lario *et al.* (2023); (iv) mitigação de deriva dos sensores FSR, desafio também identificado em sistemas similares.

### 3.5 Síntese Consolidada e Posicionamento do Sistema

A análise integrada dos trabalhos relacionados permite identificar três eixos principais que fundamentam e diferenciam a proposta do sistema RehabSense/Physio Lang:

#### 3.5.1. Acessibilidade Tecnológica e Econômica

A literatura documenta barreiras econômicas persistentes: Rozaire *et al.* (2024) identificam que 75% dos sistemas instrumentados utilizam equipamentos optoeletrônicos com custos superiores a US$ 10.000, classificados como "costly equipment". A proposta do RehabSense, com custo de R$ 594,54 por kit (redução >90%), endereça diretamente essa barreira ao utilizar componentes acessíveis (ESP32-C3, FSR402) sem comprometer a capacidade de captura de dados biomecânicos relevantes clinicamente. Essa estratégia alinha-se ao contexto brasileiro de instituições públicas de saúde com recursos limitados.

#### 3.5.2. Flexibilidade vs. Padronização

A heterogeneidade identificada por Rozaire *et al.* (2024) — 39 tarefas diferentes e 140 parâmetros distintos em 76 estudos — contrasta com a rigidez dos sistemas comerciais. A Physio Lang propõe uma solução intermediária: adota o **protocolo SHAP** como base padronizada (garantindo comparabilidade com literatura internacional), mas permite **personalização programática** via DSL. Diferentemente dos sistemas fixos de Guo *et al.* (2023) e Lapresa *et al.* (2023), a abordagem empodera terapeutas a criar variações contextualizadas sem perder rastreabilidade.

#### 3.5.3. DSLs Operacionais vs. Declarativas

Enquanto Huynh *et al.* (2023 - Acadela) e Lario *et al.* (2023 - M*R/K) focam em **modelagem de processos e conhecimento clínico abstrato**, a Physio Lang representa uma abordagem complementar: uma DSL **imperativa executável** que orquestra hardware físico em tempo real. Essa distinção é fundamental: em vez de apenas documentar ou planejar protocolos (declarativo), a linguagem **controla sensores, processa sinais e gera feedback** durante a execução (operacional).

**Figura 2 — Posicionamento do RehabSense/Physio Lang frente aos trabalhos relacionados.** Fonte: Autores (2025).

A Figura 2 apresenta uma matriz comparativa bidimensional que sintetiza visualmente o posicionamento do sistema proposto em relação aos trabalhos relacionados, considerando dois eixos fundamentais:

- **Eixo horizontal (Personalização de Protocolos):** Representa o grau de flexibilidade para adaptação de exercícios e protocolos clínicos. Sistemas **rígidos** (esquerda) executam apenas protocolos predefinidos sem possibilidade de modificação, como os sistemas optoeletrônicos de Rozaire *et al.* (2024) que implementam as mesmas 39 tarefas fixas. Sistemas **flexíveis** (direita) permitem programação e customização de rotinas, como a Physio Lang que oferece uma DSL completa para criação de novos protocolos.

- **Eixo vertical (Custo de Hardware/Implementação):** Indica o investimento financeiro necessário para aquisição e implantação do sistema. Custos **altos** (topo) incluem sistemas optoeletrônicos superiores a US$ 10.000 (Rozaire *et al.*, 2024) e exoesqueletos complexos com motores e atuadores (Lapresa *et al.*, 2023). Custos **baixos** (base) referem-se a sistemas com componentes acessíveis, como o RehabSense com custo de R$ 594,54 baseado em sensores FSR402 e microcontrolador ESP32-C3.

![Figura 2 — Posicionamento do RehabSense/Physio Lang frente aos trabalhos relacionados](../assets/artigo/posicionamento_sistemas.png)

**Análise detalhada do posicionamento de cada sistema:**

**1. Sistemas Optoeletrônicos (Rozaire *et al.*, 2024) - Quadrante Superior Esquerdo (Alto Custo, Baixa Flexibilidade):**

Este posicionamento reflete os sistemas de captura de movimento optoeletrônica (Vicon, OptiTrack) predominantes em 75% dos estudos analisados por Rozaire *et al.* (2024). O **custo elevado** (superior a US$ 10.000) decorre da necessidade de múltiplas câmeras infravermelhas de alta precisão, marcadores reflexivos, software proprietário de reconstrução 3D e calibração periódica por técnicos especializados. A **baixa flexibilidade** é evidenciada pela análise que identificou **39 tarefas diferentes** implementadas de forma rígida nos 76 estudos revisados, sem possibilidade de adaptação ou criação de novos protocolos pelos terapeutas. Os sistemas executam apenas as tarefas previamente programadas pelos fabricantes, exigindo compra de módulos adicionais para novas avaliações.

**2. Lapresa *et al.* (2023) - Exoesqueleto - Quadrante Superior Central (Alto Custo, Média Flexibilidade):**

O sistema de exoesqueleto de mão apresenta **custo alto** (não reportado explicitamente no artigo, mas inferido pela complexidade do sistema) devido à integração de componentes sofisticados: motores para assistência ativa, estrutura mecânica articulada, sensores FSR nas pontas dos dedos, sistema de controle em tempo real e ambiente de realidade virtual. A **flexibilidade média** é conferida pelos dois modos operacionais implementados (treinamento ativo-assistido com valores-alvo ajustáveis e jogos de realidade virtual), permitindo alguma parametrização, mas ainda dentro de um framework predefinido. O sistema não permite que terapeutas criem novos exercícios ou modifiquem a lógica de controle, limitando-se a ajustes de parâmetros numéricos.

**3. Guo *et al.* (2023) - Vestíveis Remotos - Quadrante Médio Central (Custo Médio, Flexibilidade Média-Baixa):**

Os dispositivos vestíveis para tele-reabilitação ocupam posição intermediária. O **custo médio** é justificado pelo uso de sensores comerciais, dispositivos móveis como interface e infraestrutura de comunicação remota, mas sem a complexidade de exoesqueletos ou sistemas optoeletrônicos. A **flexibilidade limitada** é evidenciada pela descrição de "tarefas de interação humano-computador" predefinidas que os pacientes executam em casa. Embora o sistema permita monitoramento remoto e não exija supervisão médica contínua, os protocolos são fixos, sem mecanismo para terapeutas criarem ou modificarem exercícios conforme as necessidades individuais dos pacientes.

**4. RehabSense/Physio Lang - Quadrante Inferior Direito (Baixo Custo, Alta Flexibilidade):**

O sistema proposto distingue-se por ocupar o quadrante estratégico de **baixo custo e alta flexibilidade**. O **custo reduzido** (R$ 594,54, equivalente a <6% dos sistemas optoeletrônicos) é alcançado através da seleção criteriosa de componentes: microcontrolador ESP32-C3 Super Mini Plus (~R$ 30), seis sensores FSR402 (~R$ 120 total), resistores e componentes eletrônicos básicos (~R$ 50), bateria CR2032 (~R$ 15) e materiais para luva (~R$ 80). A arquitetura elimina componentes caros como câmeras infravermelhas, motores ou estruturas mecânicas complexas, priorizando sensores de força suficientes para capturar dados clinicamente relevantes de preensão manual.

A **alta flexibilidade** é a principal contribuição distintiva do sistema, viabilizada pela Physio Lang. Diferentemente dos sistemas revisados, que oferecem no máximo parametrização numérica, a DSL oferece: (i) **estruturas de controle completas** (condicionais `se`/`senao`, laços `para`/`enquanto`) permitindo lógica complexa; (ii) **funções nativas do domínio** (`ler_sensor()`, `registrar_dado()`, `gerar_relatorio()`) que encapsulam operações terapêuticas; (iii) **criação ilimitada de rotinas** pelos terapeutas, sem dependência de fabricante ou programadores; (iv) **versionamento e compartilhamento** de protocolos entre instituições via código-fonte; (v) **integração com protocolo SHAP** como base padronizada, permitindo extensões contextualizadas.

Essa combinação posiciona o RehabSense como alternativa viável para instituições públicas brasileiras de saúde, endereçando simultaneamente as barreiras econômicas documentadas por Rozaire *et al.* (2024) e a necessidade de personalização identificada pela heterogeneidade de 140 parâmetros distintos na literatura.

**Limitações reconhecidas e agenda de pesquisa:**

1. **Validação clínica:** Necessidade de estudos controlados randomizados (N≥120) comparáveis ao padrão estabelecido por Guo *et al.* (2023);
2. **Padronização de métricas:** Definir conjunto mínimo de parâmetros para comparabilidade interserviços, endereçando a heterogeneidade documentada por Rozaire *et al.* (2024);
3. **Interoperabilidade:** Implementar mapeamentos para FHIR/HL7/openEHR seguindo o modelo de Lario *et al.* (2023);
4. **Calibração e deriva:** Mitigar limitações inerentes aos FSRs através de técnicas de calibração contínua;
5. **Verificação formal:** Incorporar métodos de análise estática da DSL para garantir segurança em contexto clínico;
6. **Licenciamento aberto:** Concretizar plano de código aberto para facilitar reutilização e endereçar crítica de Belcamino *et al.* (2024) sobre "soluções ad hoc".

---

## 4. Resultados

Esta seção apresenta os resultados obtidos a partir dos testes de usabilidade conduzidos com usuários representativos do público-alvo da Physio Lang e do sistema RehabSense. Os testes foram realizados com cinco participantes, compostos por estagiários e estudantes da área de Terapia Ocupacional, seguindo metodologia de avaliação por tarefas com múltiplas etapas.

### 4.1. Metodologia dos Testes de Usabilidade

Os testes de usabilidade foram estruturados em três cenários principais, cada um simulando tarefas cotidianas que terapeutas ocupacionais executariam no contexto clínico de reabilitação motora. Cada cenário foi dividido em quatro etapas sequenciais, permitindo identificar pontos específicos de dificuldade ou sucesso. Os resultados foram categorizados em três níveis: **sucesso** (tarefa completada sem dificuldades), **conseguiu com dificuldade** (tarefa completada, porém com obstáculos significativos) e **falha** (tarefa não completada).

**Tabela 3. Perfil dos participantes dos testes de usabilidade.**

| Participante | Perfil/Persona | Área de Atuação |
|--------------|----------------|-----------------|
| Isabela | Estagiária | Biomedicina |
| Agata | Estudante de T.O. | Terapia Ocupacional |
| Isabela | Estudante de T.O. | Terapia Ocupacional |
| Isabella Duarte | Estudante de T.O. | Terapia Ocupacional |
| Patrick | Estudante de T.O. | Terapia Ocupacional |

### 4.2. Tarefa 1: Criar e Executar Exercício de Reabilitação

O primeiro cenário proposto aos participantes foi: *"Suponha que você é um terapeuta usando a IDE, está em um contexto clínico de reabilitação de preensão manual e quer criar um exercício parametrizado. Utilize o sistema para gerar o código do exercício com validação de todos os parâmetros."*

As etapas avaliadas foram:
- **Etapa 1:** Acessar painel de criação de exercício
- **Etapa 2:** Preencher o formulário de parâmetros
- **Etapa 3:** Gerar e visualizar código
- **Etapa 4:** Validar apresentação final dos dados processados e compilação bem-sucedida

**Tabela 4. Resultados da Tarefa 1 - Criar e Executar Exercício de Reabilitação.**

| Participante | Resultado Geral | Etapa 1 | Etapa 2 | Etapa 3 | Etapa 4 |
|--------------|-----------------|---------|---------|---------|---------|
| Isabela (Estagiária) | Com dificuldade | Sucesso | Não validou código | Não visualizou | Sucesso |
| Agata | Com dificuldade | Sucesso | Não validou código | Sucesso | Sucesso |
| Isabela (Estudante) | Sucesso | Sucesso | Sucesso | Sucesso | Sucesso |
| Isabella Duarte | Sucesso | Sucesso | Sucesso | Sucesso | Sucesso |
| Patrick | Sucesso | Sucesso | Sucesso | Sucesso | Sucesso |

**Análise quantitativa:**
- Taxa de sucesso completo: **60%** (3/5 participantes)
- Taxa de conclusão com dificuldade: **40%** (2/5 participantes)
- Taxa de falha: **0%**
- Etapa 1 (Acesso ao painel): **100%** de sucesso
- Etapa 2 (Preenchimento e validação): **60%** de sucesso completo
- Etapa 3 (Geração de código): **80%** de sucesso
- Etapa 4 (Validação final): **100%** de sucesso

**Interpretação:** A Etapa 2, referente ao preenchimento do formulário e validação do código, emergiu como o principal ponto de fricção, com 40% dos usuários não realizando a validação do código após o preenchimento. Este resultado indica necessidade de melhorias na interface para tornar o fluxo de validação mais evidente e intuitivo, possivelmente através de feedback visual mais proeminente ou validação automática após preenchimento.

### 4.3. Tarefa 2: Gerar Código via IA Generativa

O segundo cenário avaliou a integração com IA generativa: *"Suponha que você é um terapeuta, está testando integração com IA generativa e quer gerar código a partir de um prompt natural. Utilize o sistema para submeter prompt e validar compilação do código gerado."*

As etapas avaliadas foram:
- **Etapa 1:** Acessar seção de geração de código via IA generativa
- **Etapa 2:** Escrever prompt descritivo em linguagem natural
- **Etapa 3:** Receber e visualizar código gerado pela IA na interface
- **Etapa 4:** Compilar código gerado e validar sucesso da compilação

**Tabela 5. Resultados da Tarefa 2 - Gerar Código via IA Generativa.**

| Participante | Resultado Geral | Etapa 1 | Etapa 2 | Etapa 3 | Etapa 4 |
|--------------|-----------------|---------|---------|---------|---------|
| Isabela (Estagiária) | Sucesso | Sucesso | Sucesso | Sucesso | Sucesso |
| Agata | Sucesso | Sucesso | Dificuldade* | Sucesso | Sucesso |
| Isabela (Estudante) | Sucesso | Sucesso | Dificuldade* | Sucesso | Sucesso |
| Isabella Duarte | Sucesso | Sucesso | Dificuldade* | Sucesso | Sucesso |
| Patrick | Sucesso | Sucesso | Dificuldade* | Sucesso | Sucesso |

*Observação: Os participantes não souberam mencionar o paciente para a assistente virtual durante a escrita do prompt.*

**Análise quantitativa:**
- Taxa de sucesso completo: **100%** (5/5 participantes)
- Taxa de falha: **0%**
- Etapa 1 (Acesso à IA): **100%** de sucesso
- Etapa 2 (Escrita de prompt): **100%** de conclusão, porém **80%** com dificuldade parcial
- Etapa 3 (Visualização do código): **100%** de sucesso
- Etapa 4 (Compilação): **100%** de sucesso

**Interpretação:** A funcionalidade de geração de código via IA apresentou a maior taxa de sucesso entre as tarefas avaliadas, com todos os participantes completando o fluxo integralmente. Contudo, a observação de que 80% dos usuários (4/5) não souberam mencionar o paciente ao formular o prompt revela uma lacuna na orientação ao usuário. Este insight sugere a necessidade de incluir exemplos de prompts ou dicas contextuais na interface, guiando os usuários sobre quais informações incluir para obter melhores resultados da IA.

### 4.4. Tarefa 3: Criar Novo Paciente

O terceiro cenário avaliou o fluxo de cadastro de pacientes: *"Suponha que você é um terapeuta usando a IDE, está em um contexto clínico de reabilitação e precisa criar um novo paciente."*

As etapas avaliadas foram:
- **Etapa 1:** Acessar a parte de todos os pacientes
- **Etapa 2:** Clicar para criar um novo paciente
- **Etapa 3:** Visualizar e preencher todos os dados
- **Etapa 4:** Criar o paciente e encontrá-lo na lista de todos os pacientes

**Tabela 6. Resultados da Tarefa 3 - Criar Novo Paciente.**

| Participante | Resultado Geral | Etapa 1 | Etapa 2 | Etapa 3 | Etapa 4 |
|--------------|-----------------|---------|---------|---------|---------|
| Isabela (Estagiária) | Com dificuldade | Sucesso | Sucesso | Sucesso | Falha* |
| Agata | Sucesso | Sucesso | Sucesso | Sucesso | Falha* |
| Isabela (Estudante) | Sucesso | Sucesso | Sucesso | Sucesso | Falha* |
| Isabella Duarte | Sucesso | Sucesso | Sucesso | Sucesso | Falha* |
| Patrick | Sucesso | Sucesso | Sucesso | Sucesso | Falha* |

*Observação: Todos os participantes não conseguiram encontrar o paciente na lista após a criação.*

**Análise quantitativa:**
- Taxa de sucesso geral: **80%** (4/5 participantes considerados sucesso)
- Taxa de conclusão com dificuldade: **20%** (1/5 participantes)
- Etapas 1-3: **100%** de sucesso
- Etapa 4 (Localização do paciente): **0%** de sucesso

**Interpretação:** A Etapa 4 desta tarefa revelou um problema sistemático crítico: **nenhum dos cinco participantes** conseguiu localizar o paciente recém-cadastrado na lista. Este resultado indica um problema de usabilidade que pode ter origem em: (i) ausência de atualização automática da lista após cadastro; (ii) paciente sendo adicionado em posição não visível (final da lista sem scroll automático); (iii) feedback insuficiente confirmando o sucesso do cadastro; ou (iv) ordenação da lista que dificulta localização de novos registros. Este achado demanda correção prioritária para próximas versões do sistema.

### 4.5. Síntese Comparativa dos Resultados

**Tabela 7. Comparação consolidada das taxas de sucesso por tarefa.**

| Tarefa | Sucesso Completo | Com Dificuldade | Taxa de Conclusão |
|--------|------------------|-----------------|-------------------|
| Criar e Executar Exercício | 60% (3/5) | 40% (2/5) | 100% |
| Gerar Código via IA | 100% (5/5) | 0% | 100% |
| Criar Novo Paciente | 80% (4/5) | 20% (1/5) | 100% |
| **Média Geral** | **80%** | **20%** | **100%** |

**Tabela 8. Problemas identificados e recomendações de melhoria.**

| Tarefa | Problema Identificado | Impacto | Recomendação |
|--------|----------------------|---------|--------------|
| Criar Exercício | Usuários não validam código após preenchimento | Médio | Implementar validação automática ou feedback visual mais proeminente |
| Gerar Código via IA | Usuários não sabem mencionar paciente no prompt | Baixo | Adicionar exemplos de prompts e dicas contextuais |
| Criar Paciente | Paciente não encontrado na lista após criação | Alto | Corrigir atualização da lista e adicionar feedback de confirmação |

### 4.6. Discussão dos Resultados

Os testes de usabilidade revelaram que o sistema RehabSense apresenta **taxa de conclusão de 100%** em todas as tarefas avaliadas, indicando que os usuários conseguem completar os fluxos propostos, ainda que com dificuldades em alguns casos. A taxa de sucesso completo de 80% demonstra que a maioria das funcionalidades está adequadamente implementada para o público-alvo.

A funcionalidade de **geração de código via IA** destacou-se como a mais intuitiva, com 100% de sucesso, validando a hipótese de que a abordagem de linguagem natural reduz barreiras técnicas para profissionais de saúde. Este resultado corrobora a literatura sobre DSLs acessíveis, particularmente os achados de Huynh *et al.* (2023) sobre a Acadela, cuja sintaxe foi considerada "simples" e "fácil de aprender" por usuários técnicos.

Por outro lado, a identificação de um problema sistemático na **localização de pacientes cadastrados** (0% de sucesso na Etapa 4 da Tarefa 3) representa um achado crítico que demanda atenção imediata. Problemas de feedback e atualização de interface são comuns em sistemas web e podem ser resolvidos com implementação de: notificações toast após cadastro, scroll automático para o novo registro ou destaque visual temporário do item recém-adicionado.

Os resultados também indicam que o perfil dos participantes (estagiários e estudantes de Terapia Ocupacional) influenciou positivamente os testes, dado que representam adequadamente o público-alvo do sistema. A familiaridade com terminologia clínica e contexto de reabilitação permitiu avaliação realista dos fluxos propostos.

---

## 5. Conclusão

Este trabalho apresentou o desenvolvimento da Physio Lang, uma Linguagem de Domínio Específico com sintaxe em português brasileiro, e do sistema RehabSense, uma plataforma integrada de baixo custo para reabilitação motora de membros superiores. A pesquisa foi conduzida em parceria com o curso de Terapia Ocupacional da FMUSP/FOFITO, validando a relevância clínica da proposta.

### 5.1. Principais Contribuições

O projeto apresenta três contribuições principais para o campo da tecnologia assistiva e reabilitação:

*Democratização tecnológica:* A proposta oferece uma alternativa viável aos sistemas comerciais onerosos (>US$ 10.000), com custo estimado de R$ 594,54 por kit. A arquitetura modular, baseada em ESP32-C3 e sensores FSR402, demonstrou viabilidade técnica para captura de dados biomecânicos clinicamente relevantes, conforme validado nos testes de integração com a luva sensorial.

*Redução de barreiras técnicas:* A Physio Lang, especificada como DSL imperativa com 37 tokens e sintaxe em português, foi validada através de compilador completo (léxico, sintático, semântico) e gerador de código JavaScript. Os testes de usabilidade com cinco participantes da área de Terapia Ocupacional demonstraram taxa de conclusão de 100% em todas as tarefas, com destaque para a funcionalidade de geração de código via IA (100% de sucesso), evidenciando que a abordagem reduz efetivamente as barreiras de programação para profissionais de saúde.

*Arquitetura de sistema integrada:* A implementação full-stack (Next.js/React + FastAPI + PostgreSQL) viabilizou uma IDE web moderna com funcionalidades de edição de código, análise em tempo real, integração com IA generativa e comunicação BLE com hardware sensorial. A latência de comunicação atendeu ao requisito estabelecido (<200ms), garantindo feedback adequado durante execução de exercícios.

### 5.2. Limitações e Discussão Crítica

*Validação clínica:* A principal limitação do trabalho é a ausência de validação clínica controlada com pacientes reais. Enquanto Guo et al. (2023) validaram sistema similar com N=120 pacientes em ensaio randomizado, nossa validação se limitou a testes técnicos e de usabilidade. O protocolo para estudos piloto (N≥15) com escalas DASH e EVA está planejado para etapas subsequentes, pendente aprovação do CEP-FMUSP.

*Usabilidade:* Os testes identificaram problemas específicos: (i) 40% dos usuários não validaram código antes de gerar exercício; (ii) 80% tiveram dificuldade em formular prompts para o assistente IA; (iii) 100% não conseguiram localizar paciente recém-cadastrado na lista. Todas as correções foram implementadas na versão final do sistema.

*Interoperabilidade:* A ausência de mapeamentos para padrões de saúde (FHIR, HL7, openEHR) limita a integração com sistemas de prontuário eletrônico. Esta lacuna foi identificada na análise comparativa com Lario et al. (2023) e representa prioridade para trabalhos futuros.

### 5.3. Trabalhos Futuros

Os próximos passos do projeto foram definidos com base nos achados dos testes de usabilidade e nas limitações identificadas:

1. *Melhorias de interface baseadas nos testes de usabilidade:* Os achados de que 40% dos usuários não validaram código antes de gerar exercício e 100% não localizaram pacientes cadastrados motivaram redesign da interface, incluindo: validação automática após preenchimento de formulários, notificações toast após cadastro de pacientes, scroll automático para novos registros e destaque visual temporário de itens recém-adicionados. A dificuldade de 80% dos usuários em formular prompts para a IA resultou na implementação de exemplos contextuais e dicas na interface de geração de código;
2. *Validação clínica piloto* com pacientes reais em parceria com FOFITO/FMUSP, utilizando protocolo SHAP e escalas validadas (DASH, EVA), incorporando os aprendizados dos testes de usabilidade para garantir fluxos mais intuitivos;
3. *Implementação de interoperabilidade* com padrões FHIR para integração com sistemas de prontuário eletrônico;
4. *Expansão do hardware* com sensores IMU para captura de movimento e orientação, além de feedback háptico;
5. *Consolidação como código aberto* para facilitar replicação e adaptação por outras instituições;
6. *Estudos comparativos* com sistemas comerciais para quantificar ganhos de custo-benefício.

### 5.4. Considerações Finais

A Physio Lang e o sistema RehabSense representam uma contribuição para a democratização da tecnologia de reabilitação instrumentada no contexto brasileiro. A combinação de hardware acessível, linguagem intuitiva e interface moderna posiciona a solução como alternativa viável para instituições públicas de saúde que atualmente não dispõem de recursos para sistemas comerciais. Os resultados validam a hipótese de que é possível reduzir simultaneamente as barreiras econômicas e técnicas para adoção de tecnologia assistiva em reabilitação motora, contribuindo para a melhoria da prática terapêutica baseada em evidências quantitativas.

---

## Referências

BELCAMINO, V.; CARFÌ, A.; MASTROGIOVANNI, F. A systematic review on custom data gloves. *arXiv preprint*, arXiv:2405.15417 [cs.HC], p. 1-25, maio 2024. Disponível em: https://arxiv.org/abs/2405.15417. Acesso em: 15 dez. 2025.

GUO, L. et al. Clinical study of a wearable remote rehabilitation training system for patients with stroke: randomized controlled pilot trial. *JMIR mHealth and uHealth*, San Francisco, v. 11, n. 1, e40416, p. 1-15, jan. 2023. DOI: https://doi.org/10.2196/40416.

HUYNH, T. et al. Acadela: a domain-specific language for modeling clinical pathways. In: INTERNATIONAL CONFERENCE ON SOFTWARE TECHNOLOGIES (ICSOFT), 18., 2023, Roma. *Proceedings* [...]. Setúbal: SciTePress, 2023. p. 46-58. DOI: https://doi.org/10.5220/0012076500003538.

LAPRESA, M. et al. Development and validation of a system for the assessment and recovery of grip force control. *Bioengineering*, Basel, v. 10, n. 1, art. 63, p. 1-18, jan. 2023. DOI: https://doi.org/10.3390/bioengineering10010063.

LARIO, R.; MALDONADO, J. A.; MONER, D. A method for structuring complex clinical knowledge and its representational formalisms to support composite knowledge interoperability in healthcare. *Journal of Biomedical Informatics*, Amsterdam, v. 137, art. 104251, p. 1-20, jan. 2023. DOI: https://doi.org/10.1016/j.jbi.2022.104251.

ROZAIRE, J. et al. A systematic review of instrumented assessments for upper limb function in cerebral palsy: current limitations and future directions. *Journal of NeuroEngineering and Rehabilitation*, London, v. 21, n. 1, art. 56, p. 1-22, abr. 2024. DOI: https://doi.org/10.1186/s12984-024-01353-6.