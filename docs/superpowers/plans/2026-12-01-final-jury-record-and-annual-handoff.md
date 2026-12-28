---
title: "Final Jury Record and Annual Handoff Implementation Plan"
created: 2026-12-01
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Final Jury Record and Annual Handoff Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Registrar a banca e o sorteio de 2026 e deixar guias reutilizáveis para o próximo ano, sem quebrar o histórico de avaliações.

**Architecture:** O documento público da Avaliação 6 é a fonte da ordem e da banca; os índices apenas apontam para ele. O teacher mantém o registro operacional e os templates anuais, enquanto `snapshots.json` continua sendo a fonte regenerável do quadro de artefatos.

**Tech Stack:** Markdown, JSON, Python 3 e `unittest`, Git, GitHub CLI.

**Spec:** `docs/superpowers/specs/2026-12-01-final-jury-record-and-annual-handoff-design.md`

## Global Constraints

- Usar exatamente a seed `corinthians` e as ordens confirmadas pelo script.
- Não alterar notas, devolutivas, clones ou o corte da Avaliação 5.
- Não reescrever os convites já divulgados nem apagar evidências versionadas.
- Manter textos em português e nomes de arquivos novos em inglês.
- Não fazer push no talks nem incluir seu ponteiro teacher nos commits de conteúdo; não adicionar coautoria.
- Teacher pode receber commit, push, tag e release `v1.16.0`.

## Review Focus

- Uma grafia diferente da seed mudaria o resultado: a verificação da Task 1 compara todos os nomes com a saída real de `sorteio.py 2026 corinthians`.
- Trocar equipes de turma ou perder os minutos de troca alteraria o calendário: a Task 1 confere sequência, horários e duração.
- Omitir um jurado ou trocar seu papel geraria registro incorreto: a Task 1 exige os seis nomes e seus papéis.
- Corrigir só o quadro gerado faria a falha do mobile retornar: a Task 2 atualiza `snapshots.json`, regenera o quadro e confirma que o acesso permanece correto.
- Copiar dados privados para os templates públicos seria vazamento: as duas tarefas verificam que os modelos usam placeholders e não contêm RAs ou notas.

---

### Task 1: Registro público e guia anual

**Files:**
- Modify: `courses/escola-de-ti/evaluation/evaluation_06_jury_presentation.md`
- Modify: `courses/escola-de-ti/classes/2026/README.md`, `class_a.md` e `class_b.md`
- Modify: `courses/escola-de-ti/README.md`
- Modify: `courses/escola-de-ti/evaluation/evaluation_04_practical_exam.md` (remover referência a arquivo inexistente)
- Create: `courses/escola-de-ti/classes/README.md`
- Create: `courses/escola-de-ti/evaluation/templates/jury_presentation_template.md`
- Commit: a spec e este plano em `docs/superpowers/`.

**Interfaces:**
- Consumes: saída real de `python3 courses/escola-de-ti/classes/sorteio.py 2026 corinthians`.
- Produces: fonte pública da ordem, composição da banca e instruções anuais; nenhuma interface de código muda.

- [ ] **Step 1: Executar a checagem inicial que deve falhar**

Run: script Python que lê `evaluation_06_jury_presentation.md` e exige `Seed: corinthians`, os seis nomes da banca e cada equipe no slot e horário correspondentes.
Expected: FAIL porque o documento ainda contém `A definir no sorteio ao vivo`.

- [ ] **Step 2: Registrar o sorteio e a banca**

Atualizar a data do frontmatter; documentar seed, comando reproduzível e os seis integrantes com seus papéis. Preencher os slots A1–A8 e B1–B7, preservando 18 min por equipe, trocas de 1 min e as reservas existentes. Substituir “A estruturar” por confirmação dos dois registros concluídos.

- [ ] **Step 3: Atualizar índices sem duplicar a tabela final**

Ligar o resultado nos READMEs das turmas e da disciplina; atualizar nomes das equipes e remover as versões fixas dos submódulos no índice geral. Criar o guia `classes/README.md` e o template genérico da banca com placeholders para ano, datas, seed, jurados, equipes e horários.

- [ ] **Step 4: Verificar o conteúdo público**

Run: repetir a checagem do Step 1; executar `python3 -m unittest discover -s courses/escola-de-ti/classes/tests -v`; validar links Markdown relativos; procurar pendências antigas na Avaliação 6; executar `git diff --check`.
Expected: ordem e horários idênticos ao script, 9 testes OK, nenhum link quebrado real ou pendência de sorteio/jurados.

- [ ] **Step 5: Commit público**

```bash
git add courses/escola-de-ti/README.md courses/escola-de-ti/classes/README.md courses/escola-de-ti/classes/2026/README.md courses/escola-de-ti/classes/2026/class_a.md courses/escola-de-ti/classes/2026/class_b.md courses/escola-de-ti/evaluation/evaluation_04_practical_exam.md courses/escola-de-ti/evaluation/evaluation_06_jury_presentation.md courses/escola-de-ti/evaluation/templates/jury_presentation_template.md docs/superpowers/specs/2026-12-01-final-jury-record-and-annual-handoff-design.md docs/superpowers/plans/2026-12-01-final-jury-record-and-annual-handoff.md
git commit -m "docs: registrar banca e sorteio final de 2026"
```

Não incluir o submódulo teacher nem fazer push.

### Task 2: Handoff do teacher, limpeza e release

**Files:**
- Modify: `data/2026/equipes/README.md`, `AGENTS.md`, `repos/README.md` e `repos/snapshots.json`
- Modify: `README.md`, `correcao/README.md`, `CHANGELOG.md` e `RELEASE.md`
- Create: `templates/annual_course_checklist.md`
- Delete: `repos/.DS_Store` (ignorado)

**Interfaces:**
- Consumes: clone `data/2026/equipes/repos/mindliner/MindLiner-Mobile` no hash `471d6e5107` e o registro público produzido na Task 1.
- Produces: release privada `v1.16.0`; nenhuma interface de correção muda.

- [ ] **Step 1: Capturar metadados e confirmar a inconsistência**

Run: `git show` e `git ls-tree` no clone do mobile para obter hash completo, data e quantidade de arquivos; validar o JSON e confirmar que a entrada atual tem `status == "sem_acesso"`.
Expected: metadados obtidos sem alterar o clone; checagem do estado desejado falha antes da correção.

- [ ] **Step 2: Atualizar a fonte e a documentação privada**

Alterar a entrada do mobile em `snapshots.json` para `ok`, com os metadados capturados e nota indicando acesso restabelecido em 30/11 e uso somente na Avaliação 6. Registrar seed, ordem e banca no índice de equipes e no AGENTS; corrigir os dois trechos históricos que ainda apresentam o mobile como atualmente inacessível. Criar o checklist anual, ligá-lo no README e documentar `v1.16.0` no changelog e release notes. Apagar apenas `repos/.DS_Store`.

- [ ] **Step 3: Regenerar e verificar o teacher**

Run: `python3 data/2026/equipes/gerar_readme_correcao.py`, validar o JSON, conferir que o quadro mantém o mobile como acessível, executar `tmp/venv-suite/bin/python -m pytest correcao/test_coletar.py -q`, validar links relativos e `git diff --check`.
Expected: regeneração não reverte a correção; testes OK; nenhum link quebrado real; nenhum arquivo de notas ou devolutiva alterado.

- [ ] **Step 4: Commit, push e release privada**

```bash
git add README.md correcao/README.md CHANGELOG.md RELEASE.md templates/annual_course_checklist.md data/2026/equipes/README.md data/2026/equipes/AGENTS.md data/2026/equipes/repos/README.md data/2026/equipes/repos/snapshots.json
git commit -m "docs: registrar banca final e preparar proximo ano"
git push origin main
git tag -a v1.16.0 -m "v1.16.0"
git push origin v1.16.0
gh release create v1.16.0 --title "v1.16.0" --notes-file RELEASE.md
```

Verificar a URL publicada e que o working tree está limpo. Não atualizar o ponteiro do teacher no talks.
