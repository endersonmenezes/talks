---
title: "Team Directory and Final Grades Implementation Plan"
created: 2026-11-30
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Team Directory and Final Grades Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publicar o diretório das 15 equipes e preparar o documento privado de fechamento com as Avaliações 4, 5 e 6.

**Architecture:** Reorganização dos assets existentes em `src/`, um resumo público único e um documento privado gerado a partir do roster, das devolutivas e das fichas de equipe. O match usa logins/aliases explícitos e mantém situações especiais visíveis.

**Tech Stack:** Markdown, SVG/PNG existentes, Python 3 stdlib para validação e consolidação.

**Spec:** `docs/superpowers/specs/2026-11-30-team-directory-and-final-grades-design.md`

## Global Constraints

- Nomes de arquivos em inglês e textos em português.
- O resumo público não contém notas, RAs, presenças, diagnósticos ou pendências privadas.
- Nota individual = Avaliação 4; Parte 2 = Avaliação 5; Parte 3 = Avaliação 6.
- Não calcular média ou NF da disciplina.
- Não alterar retroativamente as avaliações anteriores nem commitar sem pedido do usuário.

## Review Focus

- Prenomes iguais não podem gerar match para outra equipe — conferir aliases e unicidade no Task 3.
- Felipe Broetto e Thomas não são membros atuais, mas não podem desaparecer do controle privado — testar duas linhas especiais no Task 3.
- Overrides manuais de NF devem prevalecer — usar a última NF da devolutiva no Task 3.
- Os compromissos públicos descrevem o produto pretendido, não funcionamento certificado — revisar as 15 descrições no Task 2.
- A mudança para `src/` não pode quebrar README, textos ou SVGs — validar todos os links no Task 1 e repetir no Task 4.

---

### Task 1: Organização dos assets

**Files:**
- Move: `courses/escola-de-ti/classes/2026/*.{png,svg}` → `courses/escola-de-ti/classes/2026/src/`
- Modify: `classes/2026/README.md`, `final_jury_presentation_promotion.md` e os documentos do plano anterior em `docs/superpowers/`.

**Interfaces:**
- Consumes: quatro artes e `unicesumar_logo_dark.svg`.
- Produces: cinco assets sob `classes/2026/src/` e referências atualizadas.

- [ ] **Step 1: Criar verificação RED**

Verificar que os cinco destinos ainda não existem e que os links atuais não usam `src/`; a verificação do estado final deve falhar.

- [ ] **Step 2: Mover sem sobrescrever**

Criar `src/`, mover os cinco arquivos com checagem de destino ausente e preservar bytes/nomes.

- [ ] **Step 3: Atualizar referências e índice**

Atualizar links Markdown e caminhos nos documentos de trabalho. No README, representar `src/` e seus cinco arquivos em ordem.

- [ ] **Step 4: Verificar GREEN**

Confirmar cinco arquivos em `src/`, ausência dos antigos na raiz, links locais válidos, SVGs íntegros e PNGs 1200×1500.

### Task 2: Resumo público das equipes

**Files:**
- Create: `courses/escola-de-ti/classes/2026/teams.md`
- Modify: `courses/escola-de-ti/classes/2026/README.md`

**Interfaces:**
- Consumes: descrições declaradas e nomes canônicos obtidos no match de 30/11.
- Produces: 15 seções públicas, oito na Turma A e sete na Turma B.

- [ ] **Step 1: Criar verificação RED**

Exigir `teams.md`, 15 propósitos e 81 membros atuais; esperado: falha porque o arquivo ainda não existe.

- [ ] **Step 2: Escrever o resumo**

Criar uma seção por equipe com `**O que a equipe se propõe a construir:**` e `**Membros:**`. Usar descrições curtas do compromisso do produto, nomes canônicos do roster quando o vínculo estiver confirmado e o login da prova entre parênteses. Excluir Felipe Broetto e Thomas da composição atual. No caso de Andrei, distinguir `@SophyazonaToperson64` na prova e `@S7Andrei` no projeto, explicando que Sophia não é integrante adicional.

- [ ] **Step 3: Ligar o índice**

Adicionar link para `teams.md` no README e mantê-lo na estrutura ordenada da pasta.

- [ ] **Step 4: Verificar GREEN e privacidade**

Contar 15 equipes e 81 membros, procurar termos/campos de avaliação privada e validar o novo link.

### Task 3: Documento privado de notas

**Files:**
- Create: `teacher-escola-ti/data/2026/final_grades.md`
- Modify: `teacher-escola-ti/data/2026/README.md`

**Interfaces:**
- Consumes: `inscricoes.csv`, `devolutivas/*.md`, fichas de `equipes/` e o modelo A4/A5/A6 aprovado.
- Produces: 83 linhas, sendo 81 vínculos com o roster e duas situações especiais.

- [ ] **Step 1: Criar verificação RED**

Exigir 83 linhas, 81 logins únicos, NF individual em todos os vínculos, Parte 3 em branco e duas situações especiais; esperado: falha porque o documento não existe.

- [ ] **Step 2: Consolidar identidades e NFs**

Usar aliases explícitos por equipe, incluindo `Vexus9146` e `IrinXD` na MindLiner e `gabriel-guerra` na Nexus. Extrair a última NF de cada devolutiva, preservando o override de Lucca Rocha. Registrar origem de turma diferente e divergências de grafia.

- [ ] **Step 3: Gerar as tabelas por equipe**

Colunas: membro canônico, login, vínculo, nota individual, Parte 2, Parte 3 e observações. Preencher A4/A5; deixar A6 para a banca. Felipe Broetto e Thomas ficam sem vínculo no roster e com sua situação especial explícita.

- [ ] **Step 4: Atualizar o índice privado**

Adicionar `final_grades.md` à tabela de conteúdo de `data/2026/README.md`, sem alterar o roster gerado.

- [ ] **Step 5: Verificar GREEN**

Contar linhas/logins, comparar todas as NFs com as devolutivas, conferir Parte 2 por equipe e garantir que nenhuma média final foi calculada.

### Task 4: Revisão final

**Files:**
- Review: todos os arquivos anteriores.

**Interfaces:**
- Consumes: entregas dos Tasks 1–3.
- Produces: verificação de cobertura, links e separação público/privado.

- [ ] **Step 1: Repetir as verificações estruturais**

Executar os quatro conjuntos de assertions e `git diff --check` nos dois repositórios.

- [ ] **Step 2: Revisar conteúdo e amostras cruzadas**

Ler as 15 descrições e revisar manualmente todos os aliases não exatos, as duas situações especiais e uma linha por equipe contra a fonte.

- [ ] **Step 3: Conferir git status**

Listar somente os arquivos desta entrega e as mudanças anteriores ainda existentes, sem commit ou push.
