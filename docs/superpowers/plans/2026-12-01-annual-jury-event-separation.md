---
title: "Annual Jury Event Separation Implementation Plan"
created: 2026-12-01
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Annual Jury Event Separation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Separar as regras duráveis da Avaliação 6 dos dados anuais e publicar o sorteio de 2026 no GitHub.

**Architecture:** A avaliação geral mantém critérios e consolidação; `classes/<ano>/final_jury_presentation.md` guarda cada evento. Links antigos continuam válidos e os documentos anuais concentram jurados, seed, ordem e calendário.

**Tech Stack:** Markdown, Python 3, unittest, pytest, Git e GitHub CLI.

**Spec:** `docs/superpowers/specs/2026-12-01-annual-jury-event-separation-design.md`

## Global Constraints

- Preservar exatamente seed `corinthians`, ordem, seis jurados e horários já confirmados.
- A URL `evaluation/evaluation_06_jury_presentation.md` deve continuar útil.
- Não alterar notas, devolutivas, clones, resultados ou o gitlink do teacher no talks.
- Textos em português, arquivos novos em inglês e commits sem coautoria.
- Push do talks e release teacher `v1.17.0` estão explicitamente autorizados.

## Review Focus

- A URL antiga sem o evento anual pode parecer informação perdida: a Task 1 exige link visível para 2026 e preserva a rubrica.
- Um link esquecido manteria equipes no documento errado: as Tasks 1 e 2 procuram todas as referências antigas associadas a datas/ordem.
- Uma cópia divergente mudaria o evento: a Task 1 compara o documento anual à saída real do script e aos horários anteriores.
- O GitHub pode continuar antigo mesmo com Git local correto: a Task 1 verifica os dois documentos remotos após o push.
- Um template que ainda aponte para a avaliação geral recriaria o problema: a Task 1 exige destino `classes/<ano>/final_jury_presentation.md`.

---

### Task 1: Separar e publicar o talks

**Files:**
- Create: `courses/escola-de-ti/classes/2026/final_jury_presentation.md`
- Modify: `courses/escola-de-ti/evaluation/evaluation_06_jury_presentation.md`
- Modify: `courses/escola-de-ti/evaluation/templates/jury_presentation_template.md`
- Modify: `courses/escola-de-ti/classes/README.md` e `classes/2026/{README,class_a,class_b}.md`
- Modify: `courses/escola-de-ti/README.md` e `evaluation/evaluation_05_calendar.md` se o contexto do link exigir evento anual
- Commit: spec e plano em `docs/superpowers/`.

**Interfaces:**
- Consumes: conteúdo verificado de `evaluation_06_jury_presentation.md` e saída de `sorteio.py 2026 corinthians`.
- Produces: URL pública anual usada pelos links do teacher na Task 2.

- [ ] **Step 1: Confirmar a necessidade com uma checagem que falha**

Run: assert Python de que o arquivo anual existe, a avaliação geral não contém `corinthians` nem nomes dos jurados e os documentos estão ligados.
Expected: FAIL porque o arquivo anual ainda não existe.

- [ ] **Step 2: Mover somente o conteúdo anual**

Criar o documento de 2026 com formato, local, jurados, seed, ordem, calendário e registros concluídos. Reduzir a Avaliação 6 às regras gerais e a uma seção “Edições” com link para 2026. Usar “docente coordenador da disciplina” na regra de mediação.

- [ ] **Step 3: Atualizar navegação e handoff**

Apontar links de data/ordem para o novo arquivo, alinhar o resumo da reserva aos horários por turma e acrescentar o checklist curto de encerramento no guia de turmas. Ajustar o template para gerar `classes/<ano>/final_jury_presentation.md`. Preservar especificações antigas como histórico, sem reescrevê-las.

- [ ] **Step 4: Verificar, commitar e publicar**

Run: reproduzir o sorteio e comparar 15 slots e 13 trocas; exigir os seis jurados; rodar 9 testes; validar links relativos; `git diff --check`.
Commit: `docs: separar regras e banca anual de 2026`, incluindo somente os arquivos desta tarefa.
Push: `git push origin main`.
Expected: quatro commits locais publicados; o gitlink teacher não entra no commit.

- [ ] **Step 5: Confirmar o conteúdo remoto**

Run: buscar as URLs `blob/main` da avaliação geral e do evento anual.
Expected: a primeira mostra regras e link para 2026; a segunda mostra `corinthians`, os seis jurados e as equipes sorteadas, sem “A definir no sorteio ao vivo”.

### Task 2: Atualizar referências e release do teacher

**Files:**
- Modify: `data/2026/equipes/README.md`, `AGENTS.md` e as 15 fichas que contêm o link antigo
- Modify: `CHANGELOG.md` e `RELEASE.md`

**Interfaces:**
- Consumes: URL anual publicada pela Task 1.
- Produces: teacher `v1.17.0` com links para o evento anual.

- [ ] **Step 1: Atualizar os links privados**

Substituir somente o destino `courses/escola-de-ti/evaluation/evaluation_06_jury_presentation.md` por `courses/escola-de-ti/classes/2026/final_jury_presentation.md` nos documentos de 2026. Documentar a separação e a release, sem tocar em notas ou avaliações.

- [ ] **Step 2: Verificar e publicar a release**

Run: `tmp/venv-suite/bin/python -m pytest correcao/test_coletar.py -q`, validação dos 16 links e `git diff --check`.
Commit: `docs: apontar banca para registro anual`; push main; tag e push `v1.17.0`; `gh release create v1.17.0 --title "v1.17.0" --notes-file RELEASE.md`.
Expected: 21 testes OK, teacher limpo e release remota publicada. Não atualizar o gitlink no talks.

- [ ] **Step 3: Revisão final independente**

Revisar os ranges público e privado, a saída remota e o status final. Corrigir apenas problemas que alterem o significado, os links ou a publicação; registrar decisões e limpar somente o workspace temporário deste plano.
