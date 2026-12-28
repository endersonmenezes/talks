---
title: "Annual Documents Organization Implementation Plan"
created: 2026-12-04
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Annual Documents Organization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Mover os documentos operacionais de 2026 para `classes/2026/`, preservando conteúdo e links para futuras edições.

**Architecture:** Regras gerais ficam em `evaluation/`; documentos anuais ficam em `classes/<ano>/`. O teacher atualiza somente as referências necessárias, sem alterar notas ou histórico.

**Tech Stack:** Markdown, Git, Python 3 stdlib para validação e testes existentes.

**Spec:** `docs/superpowers/specs/2026-12-04-annual-documents-organization-design.md`

## Global Constraints

- Preservar conteúdo; não alterar notas nem resultados.
- Não deixar links ou referências ativas para os caminhos antigos.
- Calendário concluído; recuperação individual separada e não automaticamente concluída.
- Commit público local sem push e sem alterar o gitlink do teacher.

## Review Focus

- Um arquivo movido pode manter links calculados para a pasta antiga: verificar cada destino relativo.
- O índice geral pode continuar apontando para o caminho antigo: procurar nomes antigos em todos os Markdowns.
- O calendário pode conservar pendências falsas: status e checklist devem refletir o curso regular concluído.
- A recuperação pode ser fechada por engano: manter status próprio e separado.
- O guia de 2027 pode recriar arquivos no local errado: incluir os dois modelos no handoff anual.

---

### Task 1: Mover documentos e atualizar o talks

**Files:**
- Move: `evaluation/evaluation_05_calendar.md` → `classes/2026/evaluation_05_calendar.md`
- Move: `evaluation/individual_recovery_2026.md` → `classes/2026/individual_recovery.md`
- Modify: avaliação 5, índice geral, visão geral, classes e documentos anuais ligados.
- Commit: spec e plano em `docs/superpowers/`.

**Interfaces:**
- Consumes: arquivos e referências atuais já mapeados.
- Produces: caminhos anuais usados pelo teacher na Task 2.

- [ ] **Step 1: Checagem inicial que falha**

Run: assert Python de que os dois destinos existem e os caminhos antigos não existem.
Expected: FAIL antes da movimentação.

- [ ] **Step 2: Mover e ajustar links**

Mover com `git mv`. Ajustar link da Avaliação 5 para a apresentação geral e da banca anual; atualizar os links da track na recuperação para a nova profundidade. Atualizar apresentação, índice geral e classes.

- [ ] **Step 3: Fechar o calendário e generalizar a visão**

Marcar `status/tags: completed`, atualizar data e concluir pendências já encerradas. Generalizar “2026 (2 turmas)” para uma disciplina organizada por edições anuais. Adicionar os dois documentos ao guia de preparação do próximo ano.

- [ ] **Step 4: Verificar e commitar**

Run: script valida caminhos, links relativos, conteúdo preservado, status e ausência de referências antigas; rodar 9 testes do sorteio e `git diff --check`.
Commit: `docs: organizar documentos especificos de 2026`.
Não fazer push.

### Task 2: Atualizar referências privadas

**Files:**
- Modify: `data/2026/equipes/*.md` que citam o calendário e `suites/2026/track-05-recuperacao-individual/README.md`
- Modify: `CHANGELOG.md` e `RELEASE.md`

**Interfaces:**
- Consumes: caminhos anuais publicados localmente na Task 1.
- Produces: release privada incremental.

- [ ] **Step 1: Atualizar referências**

Trocar as referências textuais para `classes/2026/evaluation_05_calendar.md` e `classes/2026/individual_recovery.md`, sem alterar notas ou avaliações. Documentar a release.

- [ ] **Step 2: Verificar e publicar**

Run: 21 testes do coletor, 6 testes do fechamento, checagem de referências e `git diff --check`.
Commit/push no teacher, tag e release incremental; restaurar a conta gh anterior após a publicação.

- [ ] **Step 3: Revisar o resultado**

Revisar os diffs dos dois repositórios, procurar referências antigas e confirmar que somente documentos de organização mudaram. Limpar somente temporários desta tarefa.
