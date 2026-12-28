---
title: "Course Closure and Team Ranking Implementation Plan"
created: 2026-12-04
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Course Closure and Team Ranking Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Encerrar os registros do curso regular de 2026 e publicar um ranking visual das 15 equipes pela nota final da banca (A6).

**Architecture:** As consolidações finais do teacher são a fonte de A6. O ranking público duplica apenas posição, turma, equipe e A6 em Markdown e arte, sem qualquer dado individual.

**Tech Stack:** Markdown, SVG, Python 3 stdlib para verificação, Chrome DevTools para rasterização e inspeção.

**Spec:** `docs/superpowers/specs/2026-12-04-course-closure-team-ranking-design.md`

## Global Constraints

- Ordenar somente por A6, uma casa decimal em formato brasileiro.
- Não publicar membros, RAs, A4, A5, notas individuais ou situações especiais.
- Curso regular 2026 concluído; recuperação individual permanece separada.
- Manter templates e regras gerais ativos; não alterar o gitlink do teacher nem fazer push sem autorização.

## Review Focus

- Confundir A6 com média final da disciplina muda o ranking: teste compara cada linha às consolidações A/B.
- Uma nota ausente de jurado não pode entrar como zero: A6 vem pronta da fonte final aceita, sem recálculo com valores `—`.
- Arte e Markdown podem divergir: ambos devem conter as mesmas 15 tuplas ordenadas.
- Ranking pode vazar dados individuais: procurar RAs, nomes de alunos e colunas A4/A5 nos arquivos novos.
- SVG pode ficar ilegível ou cortado: inspecionar PNG renderizado e dimensões.

---

### Task 1: Ranking visual e encerramento

**Files:**
- Create: `courses/escola-de-ti/classes/2026/team_ranking.md`
- Create: `courses/escola-de-ti/classes/2026/src/team_ranking.svg`
- Create: `courses/escola-de-ti/classes/2026/src/team_ranking.png`
- Modify: `classes/2026/README.md`, `class_a.md`, `class_b.md`, `teams.md`, `final_jury_presentation.md`
- Modify: `classes/README.md`, `courses/escola-de-ti/README.md` e `evaluation/evaluation_04_practical_exam.md` para navegação/encerramento
- Commit: spec e plano em `docs/superpowers/`

**Interfaces:**
- Consumes: A6 das consolidações finais do teacher.
- Produces: ranking público visual, sem interfaces de código alteradas.

- [ ] **Step 1: Confirmar ausência com checagem que falha**

Run: Python exige os três arquivos do ranking e as 15 tuplas ordenadas.
Expected: FAIL porque o ranking ainda não existe.

- [ ] **Step 2: Gerar ranking acessível e arte**

Criar Markdown com imagem, tabela de posição/turma/equipe/A6 e metodologia curta. Criar SVG escuro de 1600×1800 com título, pódio destacado, barras proporcionais e notas. Ordem: Hospetse 93,0; Jaguara 92,5; Ergane 83,3; SAUF-BR 82,2; LhamaLog 80,4; CromoCard 79,0; Synapse 78,8; Vitryne 78,2; Nexus Athlete 77,0; Anjo Nexus 75,2; Limio 72,8; Busca Peça 68,6; Staggy 64,7; Steely 57,8; MindLiner 47,0.

- [ ] **Step 3: Encerrar documentos de 2026**

Atualizar status e tags dos documentos anuais para concluído, transformar “Próxima fase” em histórico concluído e adicionar o ranking nos índices e árvores. Não alterar regras gerais ou templates reutilizáveis.

- [ ] **Step 4: Renderizar e verificar**

Gerar PNG pelo navegador, inspecionar com leitura de mídia e corrigir cortes/contraste se necessário. Run: script compara as 15 tuplas do Markdown/SVG às consolidações, confirma ordem decrescente, ausência de dados privados e links válidos; rodar os 9 testes do sorteio e `git diff --check`.
Expected: ranking, arte e documentos consistentes; PNG legível; todos os testes OK.

- [ ] **Step 5: Commit local**

Commit `docs: encerrar curso e publicar ranking das equipes`, incluindo somente arquivos da tarefa e sem o gitlink. Não fazer push até autorização explícita.
