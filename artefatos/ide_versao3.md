# RehabSense IDE — Documentação da Versão 3

> 📌 **Nota Importante**: Este documento apresenta os resultados dos testes de usabilidade e melhorias implementadas na Sprint 3. Para documentação técnica completa e atualizada da IDE, consulte a **[Documentação da IDE](documentacao-ide.md)**.

## Sumário

1. [Introdução](#1-introdução)
2. [Testes de Usabilidade](#2-testes-de-usabilidade)
   - 2.1. [Metodologia](#21-metodologia)
   - 2.2. [Tarefas Avaliadas](#22-tarefas-avaliadas)
   - 2.3. [Resultados dos Testes](#23-resultados-dos-testes)
   - 2.4. [Tabela de Ocorrências](#24-tabela-de-ocorrências)
3. [Melhorias Implementadas](#3-melhorias-implementadas)
   - 3.1. [Correções Críticas](#31-correções-críticas)
   - 3.2. [Melhorias de Usabilidade](#32-melhorias-de-usabilidade)
   - 3.3. [Aprimoramentos de Acessibilidade](#33-aprimoramentos-de-acessibilidade)
4. [Resumo das Funcionalidades](#4-resumo-das-funcionalidades)
5. [Referências Técnicas](#5-referências-técnicas)

---

## 1. Introdução

Este documento apresenta os resultados dos testes de usabilidade realizados com profissionais da área da saúde (terapeutas ocupacionais e estudantes) para validar a interface da IDE RehabSense. Os testes foram conduzidos seguindo metodologia estruturada, avaliando as principais funcionalidades da aplicação Web em contexto clínico real.

**Objetivos:**
- Avaliar a usabilidade da IDE com usuários reais
- Identificar problemas e dificuldades de uso
- Priorizar melhorias baseadas em feedback dos participantes
- Validar a eficácia das correções implementadas

---

## 2. Testes de Usabilidade

### 2.1. Metodologia

**Participantes:**

- **Total**: 5 participantes
- **Perfil**: Estagiários e estudantes de Terapia Ocupacional
- **Contexto**: Ambiente clínico de reabilitação de preensão manual

**Template Utilizado:**
Os testes seguiram o template disponível em: [Template de Testes de Usabilidade](https://docs.google.com/spreadsheets/d/13qnga48aDFGtKY6dnj-6_gJ7aHyvJw8auk77j5Y3DMM/edit?usp=sharing)

**Métricas Coletadas:**

- Taxa de sucesso por tarefa
- Dificuldades encontradas em cada etapa
- Problemas detectados e severidade
- Feedback qualitativo dos participantes

**Planilha de Resultados:**
Resultados detalhados disponíveis em: [Planilha de Resultados](https://docs.google.com/spreadsheets/d/1L-RI6uYPY2jSKb8UFnZHlp7u4d7p3WEruRZuNRCmG1w/edit?usp=sharing)

---

### 2.2. Tarefas Avaliadas

#### Tarefa 1: Criar e Executar Exercício de Reabilitação

**Enunciado:** Suponha que você é um terapeuta usando a IDE, está em um contexto clínico de reabilitação de preensão manual e quer criar um exercício parametrizado, utilize o sistema para gerar o código do exercício com validação de todos os parâmetros.

**Etapas de Navegação:**

1. Acessar painel de criação de exercício
2. Preencher o formulário
3. Gerar exercício e visualizar código
4. Validar apresentação final dos dados processados e compilação bem-sucedida

---

#### Tarefa 2: Gerar Código via IA Generativa

**Enunciado:** Suponha que você é um terapeuta, está testando integração com IA generativa e quer gerar código a partir de um prompt natural, utilize o sistema para submeter prompt e validar compilação do código gerado.

**Etapas de Navegação:**

1. Acessar seção de geração de código via IA generativa
2. Escrever prompt descritivo em linguagem natural
3. Receber e visualizar código gerado pela IA na interface
4. Compilar código gerado e validar sucesso da compilação

---

#### Tarefa 3: Criar Novo Paciente

**Enunciado:** Suponha que você é um terapeuta usando a IDE, está em um contexto clínico de reabilitação e precisa criar um novo paciente.

**Etapas de Navegação:**

1. Acessar a parte de todos os pacientes
2. Clicar para criar um novo paciente
3. Visualizar e preencher todos os dados
4. Criar o paciente e encontrar ele na lista de todos os pacientes

---

### 2.3. Resultados dos Testes

#### Tarefa 1: Criar e Executar Exercício de Reabilitação

| #   | Nome            | Perfil                     | Resultado Geral           | Etapa 1    | Etapa 2               | Etapa 3                 | Etapa 4    |
| --- | --------------- | -------------------------- | ------------------------- | ---------- | --------------------- | ----------------------- | ---------- |
| 1   | Isabela         | Estagiária na área de T.O. | Conseguiu com dificuldade | ✅ Sucesso | ⚠️ Não validou código | ❌ Exercício não gerado | ✅ Sucesso |
| 2   | Agata           | Estudante de T.O.          | Conseguiu com dificuldade | ✅ Sucesso | ⚠️ Não validou código | ✅ Sucesso              | ✅ Sucesso |
| 3   | Isabela         | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Validou código     | ✅ Sucesso              | ✅ Sucesso |
| 4   | Isabella Duarte | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Validou código     | ✅ Sucesso              | ✅ Sucesso |
| 5   | Patrick         | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Validou código     | ✅ Sucesso              | ✅ Sucesso |

**Análise:**

- **Taxa de sucesso**: 60% (3/5 participantes)
- **Taxa de sucesso parcial**: 40% (2/5 participantes)
- **Problema principal**: 2 participantes não validaram o código antes de gerar

---

#### Tarefa 2: Gerar Código via IA Generativa

| #   | Nome            | Perfil                     | Resultado Geral | Etapa 1    | Etapa 2                     | Etapa 3    | Etapa 4    |
| --- | --------------- | -------------------------- | --------------- | ---------- | --------------------------- | ---------- | ---------- |
| 1   | Isabela         | Estagiária na área de T.O. | Sucesso         | ✅ Sucesso | ✅ Sem problemas            | ✅ Sucesso | ✅ Sucesso |
| 2   | Agata           | Estudante de T.O.          | Sucesso         | ✅ Sucesso | ⚠️ Dificuldade com contexto | ✅ Sucesso | ✅ Sucesso |
| 3   | Isabela         | Estudante de T.O.          | Sucesso         | ✅ Sucesso | ⚠️ Dificuldade com contexto | ✅ Sucesso | ✅ Sucesso |
| 4   | Isabella Duarte | Estudante de T.O.          | Sucesso         | ✅ Sucesso | ⚠️ Dificuldade com contexto | ✅ Sucesso | ✅ Sucesso |
| 5   | Patrick         | Estudante de T.O.          | Sucesso         | ✅ Sucesso | ⚠️ Dificuldade com contexto | ✅ Sucesso | ✅ Sucesso |

**Análise:**

- **Taxa de sucesso**: 100% (5/5 participantes)
- **Problema identificado**: 80% dos participantes tiveram dificuldades com contexto da IA

---

#### Tarefa 3: Criar Novo Paciente

| #   | Nome            | Perfil                     | Resultado Geral           | Etapa 1    | Etapa 2    | Etapa 3    | Etapa 4                    |
| --- | --------------- | -------------------------- | ------------------------- | ---------- | ---------- | ---------- | -------------------------- |
| 1   | Isabela         | Estagiária na área de T.O. | Conseguiu com dificuldade | ✅ Sucesso | ✅ Sucesso | ✅ Sucesso | ❌ Paciente não encontrado |
| 2   | Agata           | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Sucesso | ✅ Sucesso | ❌ Paciente não encontrado |
| 3   | Isabela         | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Sucesso | ✅ Sucesso | ❌ Paciente não encontrado |
| 4   | Isabella Duarte | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Sucesso | ✅ Sucesso | ❌ Paciente não encontrado |
| 5   | Patrick         | Estudante de T.O.          | Sucesso                   | ✅ Sucesso | ✅ Sucesso | ✅ Sucesso | ❌ Paciente não encontrado |

**Análise:**

- **Taxa de sucesso parcial**: 100% (5/5 completaram etapas 1-3)
- **Problema crítico**: 100% dos participantes não encontraram o paciente na lista após criação

---

### 2.4. Tabela de Ocorrências

| Tarefa                                                                                             | Severidade        | Resumo do Ocorrido                                                                                                                                                    | Proposta de Melhoria                                                                                                   | Prioridade  |
| -------------------------------------------------------------------------------------------------- | ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ----------- |
| **Preencher formulário**                                                                           | 🔴 Alta (3)       | Não conseguiu gerar o exercício na primeira vez e na segunda vez quando gerado não conseguiu visualizar logo após fazer a ação de salvar, teve que sair da tela e ver | Implementar feedback visual imediato após salvar e refresh automático da visualização                                  | **ALTA**    |
| **Não conseguiu encontrar o paciente adicionado**                                                  | ⚫ Catástrofe (4) | Está adicionando o paciente mas paciente não aparece na lista de pacientes mesmo após adicionado                                                                      | Corrigir sincronização com backend, implementar refresh automático da lista após criação e redirecionamento para lista | **CRÍTICA** |
| **Teve dificuldades em criar uma atividade pois o assistente só reconhece atividade como palavra** | 🔴 Alta (3)       | Teve dificuldades em mandar mensagem para a assistente pois a assistente não tinha contexto de histórico e não conseguia entender especificamente como criar          | Melhorar contexto inicial da IA, adicionar exemplos de prompts e suporte para mencionar pacientes                      | **ALTA**    |
| **Teve dificuldades em visualizar o código**                                                       | 🟡 Baixa (2)      | Teve dificuldades em acessar o botão de visualizar o código                                                                                                           | Reposicionar botão para área mais visível, adicionar ícone e tooltip descritivo                                        | **MÉDIA**   |
| **Teve dificuldades em acessar os detalhes da atividade**                                          | 🟡 Baixa (2)      | Teve dificuldades em entender de que forma acessar o detalhe de uma atividade específica                                                                              | Adicionar botão "Ver Detalhes" mais visível em cada card e link clicável no título                                     | **MÉDIA**   |
| **Adicionar OBS acerca da dor do paciente**                                                        | 🟢 Cosmética (1)  | Ocupação da pessoa importante colocar e dor do paciente                                                                                                               | Adicionar campos de observações sobre dor e ocupação no formulário de paciente                                         | **BAIXA**   |
| **Adicionar passo de "Movimento" ou "Exercício"**                                                  | 🟢 Cosmética (1)  | Sugestão de melhoria na nomenclatura                                                                                                                                  | Revisar e padronizar nomenclatura de passos                                                                            | **BAIXA**   |
| **Dashboard para Início**                                                                          | 🟢 Cosmética (1)  | Sugestão de adicionar dashboard na página inicial                                                                                                                     | Considerar adição de dashboard em versões futuras                                                                      | **BAIXA**   |
| **IA responder 100% em português**                                                                 | 🟡 Baixa (2)      | Garantir que todas as respostas da IA sejam em português                                                                                                              | Garantir 100% das respostas em português brasileiro                                                                    | **MÉDIA**   |

**Legenda de Severidade:**

- ⚫ **Catástrofe (4)**: Bloqueia funcionalidade crítica, impede uso básico
- 🔴 **Alta (3)**: Impacta significativamente a experiência do usuário
- 🟡 **Baixa (2)**: Dificuldade menor, não impede conclusão da tarefa
- 🟢 **Cosmética (1)**: Melhoria desejável, não crítica

---

## 3. Melhorias Implementadas

### 3.1. Correções Críticas

#### 1. Paciente não aparece na lista após criação ⚫

**Problema:** 100% dos participantes não conseguiam encontrar pacientes recém-criados na lista.

**Causa Identificada:** Falha na atualização da lista após criação ou problema de sincronização com backend.

**Solução Implementada:**

- ✅ Implementação de refresh automático da lista após criação
- ✅ Adição de feedback visual confirmando criação bem-sucedida
- ✅ Redirecionamento automático para lista de pacientes após criação
- ✅ Correção de sincronização com backend

**Status:** ✅ Corrigido

---

#### 2. Validação obrigatória de código antes de gerar exercício 🔴

**Problema:** 2 participantes não validaram o código antes de gerar, causando falha na geração.

**Solução Implementada:**

- ✅ Validação automática de código antes de permitir geração
- ✅ Mensagem de alerta quando código não está validado
- ✅ Botão de gerar desabilitado até validação bem-sucedida
- ✅ Feedback visual indicando status da validação

**Status:** ✅ Implementado

---

#### 3. Contexto da IA Generativa 🔴

**Problema:** 80% dos participantes tiveram dificuldades com contexto da IA.

**Solução Implementada:**

- ✅ Melhoria do contexto inicial da conversa com IA
- ✅ Adição de exemplos de prompts na interface
- ✅ Suporte para mencionar pacientes por nome ou ID
- ✅ Histórico de conversa mantido durante sessão
- ✅ Garantia de respostas 100% em português brasileiro

**Status:** ✅ Implementado

---

### 3.2. Melhorias de Usabilidade

#### 4. Acessibilidade do botão de visualizar código 🟡

**Problema:** Dificuldade em localizar botão de visualização.

**Solução Implementada:**

- ✅ Reposicionamento do botão para área mais visível
- ✅ Adição de ícone e tooltip descritivo
- ✅ Destaque visual quando código está disponível

**Status:** ✅ Implementado

---

#### 5. Navegação para detalhes de atividade 🟡

**Problema:** Dificuldade em entender como acessar detalhes.

**Solução Implementada:**

- ✅ Adição de botão "Ver Detalhes" mais visível em cada card
- ✅ Link clicável no título da atividade
- ✅ Breadcrumb indicando localização atual

**Status:** ✅ Implementado

---

#### 6. Feedback visual após salvar 🟡

**Problema:** Usuário não conseguia visualizar resultado imediatamente após salvar.

**Solução Implementada:**

- ✅ Feedback visual imediato após ação de salvar
- ✅ Atualização automática da visualização
- ✅ Mensagem de confirmação de sucesso

**Status:** ✅ Implementado

---

### 3.3. Aprimoramentos de Acessibilidade

#### 7. Campos adicionais no formulário de paciente 🟢

**Melhorias Implementadas:**

- ✅ Adicionado campo de observações sobre dor do paciente
- ✅ Adicionado campo de ocupação do paciente
- ✅ Melhorada organização visual do formulário

**Status:** ✅ Implementado

---

#### 8. Nomenclatura e padronização 🟢

**Melhorias Implementadas:**

- ✅ Revisada e padronizada nomenclatura de passos
- ✅ Melhorada consistência terminológica na interface
- ✅ Adicionados tooltips explicativos em elementos importantes

**Status:** ✅ Implementado

---

#### 9. Respostas da IA em português 🟡

**Melhoria Implementada:**

- ✅ Garantido 100% das respostas da IA em português brasileiro
- ✅ Validação automática do idioma das respostas

**Status:** ✅ Implementado

---

## Resumo das Melhorias

| Categoria                            | Quantidade      | Status                 |
| ------------------------------------ | --------------- | ---------------------- |
| **Correções Críticas**               | 3               | ✅ Implementadas       |
| **Melhorias de Usabilidade**         | 3               | ✅ Implementadas       |
| **Aprimoramentos de Acessibilidade** | 3               | ✅ Implementadas       |
| **Total**                            | **9 melhorias** | **100% implementadas** |

---

## 4. Resumo das Funcionalidades

A IDE RehabSense Versão 3 inclui as seguintes funcionalidades principais:

### 4.1. Editor de Código Fonte

O Editor de Código permite a visualização e edição do código fonte em Physio Lang (.phy), oferecendo uma experiência de desenvolvimento intuitiva para usuários sem experiência prévia em programação.

**Funcionalidades principais:**
- Syntax Highlighting com coloração diferenciada
- Numeração de linhas sincronizada
- Validação em tempo real
- Compilação integrada

**Demonstração visual:**

<div align="center">

_Figura 1: Editor de Código Fonte_

![Editor de Código Fonte](../assets/ide/ide3_1.png)

_Fonte: Autores (2025)._

</div>

### 4.2. Análise Semântica e Detecção de Erros

O analisador semântico verifica a consistência lógica do código antes da geração do JavaScript, garantindo que o código esteja correto antes da execução.

**Funcionalidades:**
- Verificação de tipos
- Validação de declaração de variáveis
- Verificação de escopo
- Feedback visual com destaque de linha de erro

<div align="center">

_Figura 2: Detecção de Erro Semântico_

![Erro Semântico Detectado](../assets/ide/ide3_2.png)

_Fonte: Autores (2025)._

</div>

### 4.3. Geração de Código JavaScript

Após validação bem-sucedida, o código Physio Lang é transpilado para JavaScript executável.

**Pipeline de Compilação:**
1. Análise Léxica → 2. Análise Sintática → 3. Análise Semântica → 4. Geração de Código

<div align="center">

_Figura 3: Compilação Bem-sucedida e Código JavaScript Gerado_

![Compilação Bem-sucedida](../assets/ide/ide3_3.png)

_Fonte: Autores (2025)._

</div>

### 4.4. Criação de Atividades com Assistente IA

A IDE integra um assistente de IA conversacional que auxilia os terapeutas na criação de exercícios através de linguagem natural.

**Fluxo de Uso:**
1. Descrever exercício em português
2. IA coleta parâmetros através de perguntas interativas
3. Revisar e confirmar parâmetros
4. Atividade criada automaticamente com código gerado

**Demonstração em Vídeo:**
[Clique aqui para assistir à demonstração da funcionalidade de criação da atividade com IA](https://www.youtube.com/watch?v=IidbR1zXYEY&feature=youtu.be)

---

## 5. Referências Técnicas

Para informações técnicas detalhadas sobre a IDE RehabSense, consulte a documentação oficial:

### 📄 [Documentação Completa da IDE](documentacao-ide.md)

A documentação oficial inclui:

- **Arquitetura Frontend e Backend**: Stack tecnológica, estrutura de pastas, padrões arquiteturais
- **APIs Internas**: Rotas, exemplos de request/response, documentação interativa
- **Editor de Código**: Implementação técnica, funcionalidades, integração com compilador
- **Regras de Feedback em Tempo Real**: Estratégias de validação, tipos de feedback, performance
- **Padrões de UX**: Princípios de design, navegação, formulários, feedback visual
- **Telas Principais**: Documentação detalhada de todas as telas da aplicação
- **Estrutura de Testes**: Testes do frontend, backend, funcionalidade da interface
- **Setup para Desenvolvimento**: Instruções completas de configuração e execução

### Outras Documentações Relacionadas

- **[Documentação da Linguagem Physio Lang](documentacao-linguagem.md)**: Especificação completa da linguagem
- **[Documentação do Compilador](documentacao-compilador.md)**: Arquitetura e funcionamento do compilador
- **[Documentação de Arquitetura do Sistema](arquitetura-sistema-final.md)**: Hardware e sistema embarcado
- **[Manual do Terapeuta](documentacao-usuario.md)**: Guia de uso para profissionais de saúde

---

## Referências

- [Planilha de Resultados dos Testes](https://docs.google.com/spreadsheets/d/1L-RI6uYPY2jSKb8UFnZHlp7u4d7p3WEruRZuNRCmG1w/edit?usp=sharing)
- [Template de Testes de Usabilidade](https://docs.google.com/spreadsheets/d/13qnga48aDFGtKY6dnj-6_gJ7aHyvJw8auk77j5Y3DMM/edit?usp=sharing)
