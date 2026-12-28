---
title: "Seeded Team Draw Implementation Plan"
created: 2026-12-01
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Seeded Team Draw Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Criar uma CLI pública que sorteie separadamente as equipes das Turmas A e B, sempre com a mesma ordem para o mesmo ano e seed.

**Architecture:** Um único módulo Python lê `<ano>/teams.md`, extrai os títulos das equipes e ordena cada turma por SHA-256 de ano, seed, turma e equipe. A CLI resolve a entrada em relação ao próprio arquivo e imprime o resultado sem modificar documentos.

**Tech Stack:** Python 3, biblioteca padrão (`argparse`, `hashlib`, `pathlib`, `re`), `unittest`.

**Spec:** `docs/superpowers/specs/2026-12-01-seeded-team-draw-design.md`

## Global Constraints

- Executar `python3 sorteio.py 2026 seed` a partir de `courses/escola-de-ti/classes/`.
- Ler `<ano>/teams.md`; não duplicar os nomes das equipes no código.
- Usar somente a biblioteca padrão e não alterar o calendário nem salvar resultados.
- Exigir Turma A e Turma B, ambas com equipes; rejeitar seed vazia e nomes duplicados na mesma turma.
- Manter textos em português e nomes de arquivos no padrão existente.
- Não incluir no commit o ponteiro modificado do submódulo teacher; não fazer push nem adicionar coautoria.

## Review Focus

- Arquivo com equipes em outra ordem deve produzir o mesmo sorteio: `test_draw_is_repeatable_and_input_order_independent`.
- Arquivo sem uma das turmas, turma vazia ou equipe duplicada deve falhar sem resultado parcial: testes de validação em `load_teams`.
- Seed com espaços ou Unicode deve funcionar como texto, enquanto seed vazia deve falhar: testes de `main`.
- Execução a partir de outro diretório deve localizar o mesmo `teams.md`: teste de subprocesso com `cwd` temporário.
- Ano inexistente deve encerrar com código 2 e mensagem clara: teste de erro da CLI.

---

### Task 1: CLI reprodutível, testes e documentação

**Files:**
- Create: `courses/escola-de-ti/classes/sorteio.py`
- Create: `courses/escola-de-ti/classes/tests/test_sorteio.py`
- Modify: `courses/escola-de-ti/classes/2026/README.md`

**Interfaces:**
- Produces: `load_teams(path: pathlib.Path) -> dict[str, list[str]]`.
- Produces: `draw_teams(teams: dict[str, list[str]], year: str, seed: str) -> dict[str, list[str]]`.
- Produces: `main(argv: list[str] | None = None) -> int`; argumentos posicionais `year` e `seed`.

- [ ] **Step 1: Escrever os testes que falham**

Criar uma fixture Markdown temporária com `Alpha` e `Beta` na Turma A e `Gamma` e `Delta` na Turma B e testar:

- `test_load_teams_reads_class_headings`: os dicionários contêm exatamente `Turma A` e `Turma B`, com os nomes dos títulos `###` e sem membros ou descrições.
- `test_draw_is_repeatable_and_input_order_independent`: duas chamadas com `2026` e `seed-teste` são iguais; inverter as listas de entrada não altera o resultado; cada saída contém todas as equipes uma única vez; `outra-seed` altera a ordem de ao menos uma turma.
- `test_draw_uses_sha256_namespaced_by_year_seed_class_and_team`: calcular independentemente `sha256(f"{year}\0{seed}\0{team_class}\0{team}".encode("utf-8")).hexdigest()` e comparar a ordem esperada, incluindo desempate pelo nome.
- `test_load_teams_rejects_missing_empty_or_duplicate_classes`: cada entrada inválida gera `ValueError` com mensagem em português.
- `test_main_rejects_empty_seed_and_missing_year`: `main(["2026", ""])` e subprocesso com ano inexistente retornam erro 2, sem lista parcial.
- `test_cli_runs_outside_script_directory`: subprocesso usando caminho absoluto do script e `cwd` temporário retorna 0 e contém as duas turmas.
- `test_real_2026_directory`: `load_teams` encontra 8 equipes na Turma A e 7 na Turma B; duas execuções reais com a mesma seed produzem saída byte a byte idêntica.

- [ ] **Step 2: Executar os testes e confirmar a falha esperada**

Run: `python3 -m unittest discover -s courses/escola-de-ti/classes/tests -v`
Expected: FAIL porque `sorteio.py` ainda não existe; nenhum teste deve falhar por erro na própria fixture.

- [ ] **Step 3: Implementar parsing, sorteio e CLI**

Em `sorteio.py`, implementar as três interfaces acima. O parser deve considerar somente títulos `## Turma A`, `## Turma B` e seus filhos `###`, ignorando o restante do Markdown. `draw_teams` deve ordenar por `(hash_sha256, nome)`, sem modificar as listas recebidas. `main` deve validar a seed, chamar as funções, imprimir cabeçalho com ano e seed e listar cada turma a partir de 1; `argparse` deve converter erros de arquivo ou validação em código 2.

- [ ] **Step 4: Executar a suíte e confirmar que todos os testes passam**

Run: `python3 -m unittest discover -s courses/escola-de-ti/classes/tests -v`
Expected: todos os testes PASS, exit 0.

- [ ] **Step 5: Documentar o uso**

Adicionar ao README de 2026 uma seção “Sorteio das apresentações” com `cd courses/escola-de-ti/classes`, `python3 sorteio.py 2026 <seed>`, exemplo de seed entre aspas e a garantia de reprodutibilidade. Atualizar a árvore para ter `classes/` como raiz, incluindo `sorteio.py`, `tests/test_sorteio.py` e o conteúdo existente de `2026/`.

- [ ] **Step 6: Verificar o cenário real e o diff final**

Run: executar duas vezes `python3 courses/escola-de-ti/classes/sorteio.py 2026 banca-final`, comparar as saídas e conferir visualmente 8 nomes em A e 7 em B; executar com outra seed e com ano inexistente.
Run: `python3 -m unittest discover -s courses/escola-de-ti/classes/tests -v`
Expected: saídas iguais para a mesma seed, ordens diferentes para as seeds escolhidas e código 2 para ano inexistente; testes PASS.
Run: `git diff --check` e `git status --short --untracked-files=all`.
Expected: nenhum erro de whitespace; somente os arquivos desta tarefa e o ponteiro teacher preexistente.

- [ ] **Step 7: Commit público**

```bash
git add courses/escola-de-ti/classes/sorteio.py courses/escola-de-ti/classes/tests/test_sorteio.py courses/escola-de-ti/classes/2026/README.md docs/superpowers/specs/2026-12-01-seeded-team-draw-design.md docs/superpowers/plans/2026-12-01-seeded-team-draw.md
git commit -m "feat: adicionar sorteio reprodutivel das equipes"
```

Não fazer push.
