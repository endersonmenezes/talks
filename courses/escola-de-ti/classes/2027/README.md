---
title: Escola de TI — Classes 2027
type: index
status: draft
area: career
project: escola-de-ti
tags:
  - kind/index
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/draft
created: 2026-12-28
updated: 2026-12-28
---
# Turmas 2027

Espaço preparado para as turmas de 2027 da disciplina **Escola de TI**
(Engenharia de Software, UniCesumar). A partir desta edição, o curso é
**anual e dividido em 2 semestres**, com acompanhamento da turma ao longo
do ano inteiro.

- **1º semestre — Teoria e Prática:** combina fundamentação e trabalho prático.
- **2º semestre — Foco em Prática:** concentra o trabalho na prática.

A edição ainda não começou. Datas, equipes, seeds e resultados serão
preenchidos ao longo do ano. A ementa detalhada e o sistema de avaliação
estão **pendentes de revisão** para este formato; o modelo de 2026 permanece
em [`evaluation/`](../../evaluation/README.md) apenas como registro anterior.

O histórico da edição anterior permanece em [Turmas 2026](../2026/README.md).
O guia anual está em [`classes/README.md`](../README.md).

## Semestres

| Semestre | Foco | Registro |
| --- | --- | --- |
| 1º semestre | Teoria e prática | [Semestre 1](semester_1.md) — ementa e calendário a definir |
| 2º semestre | Foco em prática | [Semestre 2](semester_2.md) — ementa e calendário a definir |

## Turmas

| Turma | Equipes | Nota |
| --- | --- | --- |
| [Turma A](class_a.md) | a definir | edição preparada |
| [Turma B](class_b.md) | a definir | edição preparada |

## Estrutura

```
classes/2027/
├── README.md
├── semester_1.md
├── semester_2.md
├── class_a.md
├── class_b.md
├── evaluation_05_calendar.md
├── final_jury_presentation.md
├── individual_recovery.md
├── team_ranking.md
└── teams.md
```

Os arquivos de Avaliação 5, banca, recuperação e ranking permanecem como
placeholders da edição. Eles só serão confirmados, adaptados ou substituídos
depois da revisão do sistema de avaliação para o formato anual.

## Diretório das equipes

- [Semestre 1 — Teoria e Prática](semester_1.md)
- [Semestre 2 — Foco em Prática](semester_2.md)
- [Equipes 2027 — placeholders](teams.md)
- [Calendário da Avaliação 5](evaluation_05_calendar.md) — pendente de revisão
- [Banca final de 2027](final_jury_presentation.md) — pendente de revisão
- [Recuperação individual de 2027](individual_recovery.md) — pendente de revisão
- [Ranking das equipes](team_ranking.md) — publicar somente após o fechamento da edição

## Sorteio das apresentações

O script [`sorteio.py`](../sorteio.py) lê as equipes de `2027/teams.md`.
Substitua os placeholders antes de sortear, e somente se a avaliação revisada
ainda usar esse sorteio:

```bash
cd courses/escola-de-ti/classes
python3 sorteio.py 2027 "<seed escolhida ao vivo>"
```

## Calendário

Datas, locais e horários serão registrados neste índice e nos arquivos de
semestre quando a edição for aberta. Não reutilizar o calendário de 2026.
