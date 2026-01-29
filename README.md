<p align="center">
  <a href="https://www.inteli.edu.br/">
    <img src="assets/logo_inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" width="35%" style="margin-right: 30px;">
  </a>
  <a href="https://www.fm.usp.br/fmusp/">
    <img src="assets/logo_parceiro.jpg" alt="FMUSP - Faculdade de Medicina da USP" width="35%">
  </a>
</p>

<br>

# RehabSense - IDE Programavel para Avaliacao e Treino de Padroes de Preensao Manual

## Modulo: IDE Programavel para Dispositivos Sensoriais

## Integrantes

- [Davi Basa](https://www.linkedin.com/in/davi-basa/)
- [Eduardo Fidelis Chaves](https://www.linkedin.com/in/eduardo-fidelis-chaves/)
- [Eduardo Rizk](https://www.linkedin.com/in/eduardo-rizk/)
- [Guilherme Lopes de Carvalho](https://www.linkedin.com/in/guilhermelopescarvalho/)
- [Joao Carbone](https://www.linkedin.com/in/joao-carbone/)
- [Joao Gabriel de Ouro Preto](https://www.linkedin.com/in/joao-gabriel-ouro-preto/)
- [Lucas Magalhaes](https://www.linkedin.com/in/lucasmaga00/)
- [Mateus Beppler Pereira](https://www.linkedin.com/in/mbepplerp)

---

## Professores (Instrutores e Orientadores)

- [Ana Cristina dos Santos](https://www.linkedin.com/in/anacristinadossantos/)
- [Cristina Gramani](https://www.linkedin.com/in/cristina-gramani-79250363/)
- [Filipe Goncalves](https://www.linkedin.com/in/filipe-gonçalves-08a55015b/)
- [Francisco Escobar](https://www.linkedin.com/in/francisco-escobar/)
- [Lisane Valdo](https://www.linkedin.com/in/lisane-valdo/)
- [Rafael Will M. de Araujo](https://www.linkedin.com/in/rafaelwillaraujo/)
- [Rodolfo Goya](https://www.linkedin.com/in/rodolfo-goya/)
- [Tomaz Mikio Sasaki](https://www.linkedin.com/in/tmsasaki/)

---

## Sumário

1. [Descrição do Projeto](#descricao-do-projeto)
2. [Getting Started](#getting-started)
3. [Linguagem de Programação](#linguagem-de-programacao)
4. [Dispositivo Físico](#dispositivo-fisico)
5. [Documentação Principal](#documentacao-principal)
6. [Estrutura de Pastas](#estrutura-de-pastas)
7. [Instalação, Configuração e Execução](#instalacao-configuracao-e-execucao)
   - 7.1. [Pré-requisitos](#pre-requisitos)
   - 7.2. [Backend (FastAPI + PostgreSQL)](#backend-fastapi--postgresql)
   - 7.3. [Frontend (Next.js)](#frontend-nextjs)
8. [Tecnologias Utilizadas](#tecnologias-utilizadas)
9. [Histórico de Versões](#historico-de-versoes)
10. [Artigo Científico](#artigo-cientifico)
11. [Licença](#licenca--license)

---

## Descricao do Projeto

O **RehabSense** e uma plataforma voltada a **reabilitacao da funcao manual** por meio de dispositivos sensoriais e uma **IDE programavel** que permite a terapeutas ocupacionais e fisioterapeutas **criar e personalizar atividades de treino e avaliacao** de padroes de **preensao manual** em pacientes com **deficits de forca muscular e coordenacao motora fina**.

O sistema preve a integracao entre:
- Um **dispositivo fisico sensorial** (como luva ou objetos instrumentados com sensores);
- Uma **interface paciente-dispositivo**, que coleta dados de forca, movimento e pressao;
- Uma **interface para o terapeuta**, que permite a configuracao e acompanhamento das atividades via compilador proprio da linguagem RehabSense.

---

## Getting Started

### Execução Rapida

Para executar o projeto rapidamente, siga estes passos:

1. **Clone o repositorio:**
   ```bash
   git clone <url-do-repositorio>
   cd 2025-2B-T11-CC08-G02
   ```

2. **Inicie o Backend:**
   ```bash
   cd src/ide/backend
   docker-compose up -d
   ```
   O backend estara disponivel em `http://localhost:8000`

3. **Inicie o Frontend:**
   ```bash
   cd src/ide/frontend
   npm install
   npm run dev
   ```
   O frontend estara disponivel em `http://localhost:3000`

4. **Acesse a IDE:**
   Abra seu navegador em `http://localhost:3000` e comecar a criar atividades de reabilitacao usando a linguagem Physio Lang.

Para instrucoes detalhadas de instalacao e configuracao, consulte a secao [Instalacao, Configuracao e Execucao](#instalacao-configuracao-e-execucao).

---

## Linguagem de Programacao

O projeto utiliza a linguagem de dominio especifico (DSL) **Physio Lang** (_Physiotherapy Language_), desenvolvida especificamente para este projeto.

- **Nome da linguagem:** **Physio Lang**
- **Extensao de arquivos:** `.phy`
- **Propósito:** Linguagem de programacao criada para permitir que terapeutas ocupacionais e fisioterapeutas criem rotinas de exercicios, avaliacoes e registros clinicos de forma estruturada e automatizada.

A **Physio Lang** e uma linguagem voltada para a **reabilitacao motora de membros superiores**, com foco em atividades relacionadas a **prensao manual**. Sua sintaxe e semelhante ao Python, mas simplificada e adaptada ao portugues.

Para mais detalhes sobre a linguagem, consulte a [Documentacao da Linguagem](artefatos/documentacao-linguagem.md).

---

## Dispositivo Fisico

O projeto utiliza uma **Luva Sensorial** como dispositivo fisico para captura de dados de preensao manual.

- **Nome do dispositivo:** **Luva Sensorial RehabSense**
- **Tecnologia de comunicacao:** **Bluetooth Low Energy (BLE)**
- **Microcontrolador:** ESP32 C3 Super Mini Plus
- **Sensores:** 5 sensores distribuidos nos dedos (polegar, indicador, medio, anelar e minimo)
- **Alimentacao:** Bateria CR2032 (3V)

A luva sensorial permite a captura em tempo real de dados de forca, pressao e movimento dos dedos durante exercicios de reabilitacao, transmitindo essas informacoes via Bluetooth Low Energy para a IDE, onde os dados sao processados e analisados.

Para mais detalhes sobre o hardware e arquitetura do sistema, consulte a [Documentacao de Arquitetura](artefatos/arquitetura-sistema-final.md).

---

## Documentacao Principal

O projeto possui quatro documentos principais que detalham os componentes essenciais do sistema:

### 1. Linguagem de Programacao
📄 **[Documentacao da Linguagem Physio Lang](artefatos/documentacao-linguagem.md)**

Documentacao completa da linguagem de dominio especifico desenvolvida para o projeto, incluindo tipos de dados, gramatica formal, funcoes nativas, regras semanticas e exemplos de uso.

### 2. Compilador
📄 **[Documentacao do Compilador](artefatos/documentacao-compilador.md)**

Documentacao tecnica do compilador Physio Lang, detalhando o analisador semantico, gerador de codigo, estrategias de traducao e ambiente de execução.

### 3. IDE (Interface de Desenvolvimento)
📄 **[Documentacao da IDE](artefatos/documentacao-ide.md)**

Documentacao da interface web de desenvolvimento, incluindo funcionalidades, arquitetura, estrtura de pastas, passo a passo para execução e próximos passos.

### 4. Hardware
📄 **[Documentacao de Arquitetura do Sistema](artefatos/arquitetura-sistema-final.md)**

Documentacao completa da arquitetura de hardware, incluindo circuito eletronico, luva sensorial, diagrama de blocos, protocolos de comunicacao, limitacoes e proximos passos.

---

## Estrutura de Pastas

```
/
├── assets/                     # Imagens, diagramas e logos
├── artefatos/                  # Documentos e entregas das sprints
├── src/                        # Codigo-fonte
│   ├── lexer.py               # Analisador lexico
│   ├── parser.py              # Analisador sintatico
│   ├── semantic.py            # Analisador semantico
│   ├── codegen.py             # Gerador de codigo
│   └── ide/                   # IDE Web
│       ├── frontend/          # Interface Next.js
│       └── backend/           # API FastAPI
├── testes/                     # Arquivos de teste .phy
│   ├── pseudocodigos/         # Pseudocodigos de exemplo
│   └── logs_execucao/         # Logs de execucao dos testes
├── .gitignore
└── README.md
```

---

## Instalacao, Configuracao e Execução

### Pre-requisitos

- [Docker](https://docs.docker.com/get-docker/) e Docker Compose
- Node.js 18+ e npm
- Git

### Backend (FastAPI + PostgreSQL)

1. Navegue ate o diretorio do backend:

```bash
cd src/ide/backend
```

2. Configure as variaveis de ambiente:

```bash
cp .env.example .env
```

3. Inicie os containers (API + banco de dados):

```bash
docker-compose up -d
```

O backend estara disponivel em: `http://localhost:8000`

Documentacao da API: `http://localhost:8000/docs`

### Frontend (Next.js)

1. Navegue ate o diretorio do frontend:

```bash
cd src/ide/frontend
```

2. Instale as dependencias:

```bash
npm install
```

3. Inicie o servidor de desenvolvimento:

```bash
npm run dev
```

O frontend estara disponivel em: `http://localhost:3000`

---

## Tecnologias Utilizadas

### Frontend
- Next.js 16
- React 19
- TypeScript
- Tailwind CSS
- Radix UI
- TanStack Query
- Zustand / Jotai

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic
- OpenAI API
- LangGraph

### Compilador
- Python 3.11+
- PLY (Python Lex-Yacc) - conceitos

---

## Historico de Versoes

- **Sprint 1**: Entendimento da Experiencia do Usuario, Entendimento de Negocio e Definicao da Arquitetura do Sistema
- **Sprint 2**: Analisador Lexico, IDE - Versao 1 (Integracao com o Analisador Lexico) e Artigo Cientifico (Versao 1)
- **Sprint 3**: Analisador Lexico e Sintatico, IDE - Versao 2 (Expansao Sintatica e Interacao Multitarefa) e Artigo Cientifico (Versao 2)
- **Sprint 4**: IDE Versao 3 - Analise Semantica, Geracao de Codigo e Testes de Usabilidade, Artigo Cientifico (Versao 3) e Analisador Lexico, Sintatico, Semantico e Gerador de Codigo (Prototipo Integrador)
- **Sprint 5**: Analisador Lexico, Sintatico, Semantico e Gerador de Codigo - Prototipo Integrador Final, IDE Versao Final - Prototipo Integrador com Dispositivos Sensoriais e Artigo Cientifico (Versao Final - SBC)

---

## Artigo Cientifico

⚠️ **Aviso Importante:** O artigo cientifico final deste projeto segue o **padrao SBC (Sociedade Brasileira de Computacao)**. Para mais informacoes sobre o formato e diretrizes de submissao, consulte a [Documentacao do Artigo](artefatos/artigo.md).

---

## Licenca / License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg">
<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <a property="dct:title" rel="cc:attributionURL" href="">RehabSense</a> by Inteli - Instituto de Tecnologia e Lideranca e FMUSP - Faculdade de Medicina da USP e licenciado sob
  <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer">
  Attribution 4.0 International</a>.
</p>

