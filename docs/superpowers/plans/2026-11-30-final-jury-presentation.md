---
title: "Banca Final Implementation Plan"
created: 2026-11-30
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Banca Final Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Preparar o cronograma sem sorteio prévio, documentar a evolução das 15 equipes e entregar convites visuais e textuais para as bancas.

**Architecture:** Edição direta das notas Markdown existentes, inspeção Git sem alterar os clones e geração de artes vetoriais com exportação PNG. As evidências privadas ficam separadas dos materiais públicos de divulgação.

**Tech Stack:** Markdown, Git, Python 3 para coleta/comparação, SVG e ferramenta local de rasterização disponível.

**Spec:** `docs/superpowers/specs/2026-11-30-final-jury-presentation-design.md`

## Global Constraints

- Não commitar nem enviar o repositório público `talks`.
- Não fazer checkout, commit ou alteração de código nos repositórios das equipes.
- Evidências posteriores a 08/11 não alteram retroativamente a Avaliação 5.
- Não publicar nas redes sociais nem expor dados privados nas artes.

## Review Focus

- A Turma A deve totalizar 151 min até 21:31; a Turma B, 132 min até 21:12 — conferir por script no Task 1.
- Nenhum nome de equipe pode permanecer associado a slot na banca — buscar os 15 nomes no Task 1.
- Todo repositório inacessível deve ser identificado como lacuna, não como ausência de evolução — revisar o resumo no Task 2.
- Commits e arquivos alterados não comprovam funcionamento ponta a ponta — cada ficha deve separar evolução e pendências no Task 2.
- Datas, horário e local devem coincidir nas duas artes e nos dois canais de texto — conferir conteúdo e imagens no Task 3.

---

### Task 1: Cronograma e sorteio ao vivo

**Files:**
- Modify: `courses/escola-de-ti/evaluation/evaluation_06_jury_presentation.md`

**Interfaces:**
- Consumes: formato de 10 min de pitch + 8 min de perguntas e janela das 19:00 às 22:00.
- Produces: oito slots A e sete slots B sem equipes atribuídas, com trocas de 1 min entre slots.

- [ ] **Step 1: Substituir a ordem anterior por slots a sortear ao vivo**

Atualizar `updated` para 2026-11-30, remover a referência à ordem da Avaliação 5 e preencher as colunas de equipe com “A definir no sorteio ao vivo”. Usar 19:00–19:18, troca 19:18–19:19 e repetir até 21:13–21:31 na Turma A; na Turma B, terminar a última banca às 21:12.

- [ ] **Step 2: Ajustar totais, folgas e pendências**

Registrar 144 + 7 = 151 min na A, reserva 21:31–22:00; 126 + 6 = 132 min na B, folga 21:12–21:30 e reserva 21:30–22:00. Substituir o item de confirmar ordem por realizar o sorteio ao vivo.

- [ ] **Step 3: Verificar horários e remoção dos nomes**

Rodar um script Python que recalcule os blocos e um `Grep` com os 15 nomes. Esperado: términos 21:31/21:12 e nenhum nome de equipe na tabela.

### Task 2: Evolução das 15 equipes

**Files:**
- Modify: `courses/escola-de-ti/evaluation/teacher-escola-ti/data/2026/equipes/{anjo-nexus,ergane,limio,nexus-athlete,sauf-br,synapse,staggy,vitryne,cromocard,lhamalog,hospet,mindliner,busca-peca,steely,jaguara}.md`
- Modify: `courses/escola-de-ti/evaluation/teacher-escola-ti/data/2026/equipes/README.md`
- Modify: `courses/escola-de-ti/evaluation/teacher-escola-ti/data/2026/equipes/AGENTS.md`, apenas para registrar a nova revisão concluída.

**Interfaces:**
- Consumes: `repos/snapshots.json`, clones em `repos/`, revisões de 19/11 e branches remotas atuais.
- Produces: seção `### Evolução até a banca (30/11)` por ficha e panorama agregado no README.

- [ ] **Step 1: Atualizar referências remotas sem mudar worktrees**

Executar `git fetch --all --prune` nos clones principais e nos clones `@develop`, `@dev`, `@atual` e de código complementar. Ignorar duplicatas de PRs quando outro clone do mesmo repositório já foi atualizado. Registrar falhas de acesso explicitamente.

- [ ] **Step 2: Produzir uma matriz de comparação**

Para cada repositório, comparar `frozen_hash`/hash extra com a branch remota correspondente; coletar hash atual, data, commits exclusivos, arquivos alterados e resumo de mudanças. Priorizar branches declaradas (`develop`, `dev`, `Development`) e branches de código ainda não integradas, distinguindo-as da entrega principal.

- [ ] **Step 3: Ler as mudanças relevantes por equipe**

Inspecionar logs e diffs de código, testes, documentação, infraestrutura e integração. Confirmar se pendências de 19/11 foram resolvidas; não inferir funcionamento apenas pelo volume de commits.

- [ ] **Step 4: Registrar evolução e pendências**

Acrescentar duas a cinco evidências objetivas por ficha, com commits/branches quando úteis, seguidas das pendências para a banca. Atualizar README e AGENTS com a cobertura e as lacunas da revisão.

- [ ] **Step 5: Verificar cobertura**

Contar 15 ocorrências de `### Evolução até a banca (30/11)` e conferir que todas as equipes aparecem no panorama. Não executar ou instalar dependências dos projetos nesta revisão.

### Task 3: Artes e textos de convite

**Files:**
- Create: `courses/escola-de-ti/classes/2026/src/final_jury_presentation_class_a.svg`
- Create: `courses/escola-de-ti/classes/2026/src/final_jury_presentation_class_a.png`
- Create: `courses/escola-de-ti/classes/2026/src/final_jury_presentation_class_b.svg`
- Create: `courses/escola-de-ti/classes/2026/src/final_jury_presentation_class_b.png`
- Create: `courses/escola-de-ti/classes/2026/final_jury_presentation_promotion.md`
- Create: `courses/escola-de-ti/classes/2026/src/unicesumar_logo_dark.svg`

**Interfaces:**
- Consumes: datas e locais confirmados no design e no cronograma.
- Produces: convites 1200×1500 e textos prontos para copiar no LinkedIn e WhatsApp.

- [ ] **Step 1: Criar a identidade visual em SVG**

Gerar duas peças editoriais originais com o logotipo oficial fornecido para fundo escuro, “Bancas Finais — Escola de TI”, Turma A/B, 01/12 ou 02/12, 19h, Auditório Dona Etelvina — Bloco 7, UniCesumar, quantidade de equipes e “Evento aberto à comunidade”.

- [ ] **Step 2: Exportar para PNG e inspecionar**

Rasterizar em 1200×1500 com a ferramenta local disponível. Abrir os dois PNGs com `ReadMediaFile`; esperado: textos íntegros, contraste alto, margens seguras e nenhum elemento cortado.

- [ ] **Step 3: Escrever os textos por canal**

Criar uma publicação LinkedIn que cubra as duas noites e duas mensagens curtas de WhatsApp, uma por turma, com convite, data, horário e local. Não divulgar notas ou informações privadas.

- [ ] **Step 4: Validar a entrega pública**

Comparar datas, horários e local entre Markdown, SVG e cronograma. Confirmar que os quatro arquivos de imagem existem e que os PNGs têm 1200×1500.

### Task 4: Verificação final

**Files:**
- Review: todos os arquivos anteriores.

**Interfaces:**
- Consumes: entregas dos Tasks 1–3.
- Produces: relatório final com arquivos alterados, cobertura e limitações.

- [ ] **Step 1: Revisar diffs e arquivos gerados**

Executar `git status --short` na raiz pública e no teacher privado; revisar apenas os arquivos desta tarefa, sem apagar mudanças preexistentes.

- [ ] **Step 2: Checar consistência final**

Repetir as verificações de cronograma, 15 fichas e dimensões das imagens. Informar qualquer repositório inacessível e qualquer comportamento não verificado por execução.
