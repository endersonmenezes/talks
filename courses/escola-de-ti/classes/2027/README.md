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
(Engenharia de Software, UniCesumar). A edição ainda não começou: datas,
equipes, seeds e resultados serão preenchidos ao longo do ano.

O histórico da edição anterior permanece em [Turmas 2026](../2026/README.md).
O guia anual está em [`classes/README.md`](../README.md).

## Turmas

| Turma | Equipes | Nota |
| --- | --- | --- |
| [Turma A](class_a.md) | a definir | edição preparada |
| [Turma B](class_b.md) | a definir | edição preparada |

## Estrutura

```
classes/2027/
├── README.md
├── class_a.md
├── class_b.md
├── evaluation_05_calendar.md
├── final_jury_presentation.md
├── individual_recovery.md
├── team_ranking.md
└── teams.md
```

## Diretório das equipes

- [Equipes 2027 — placeholders](teams.md)
- [Calendário da Avaliação 5](evaluation_05_calendar.md)
- [Banca final de 2027](final_jury_presentation.md)
- [Recuperação individual de 2027](individual_recovery.md)
- [Ranking das equipes](team_ranking.md) — publicar somente após a banca

## Sorteio das apresentações

O script [`sorteio.py`](../sorteio.py) lê as equipes de `2027/teams.md`.
Substitua os placeholders antes de sortear:

```bash
cd courses/escola-de-ti/classes
python3 sorteio.py 2027 "<seed escolhida ao vivo>"
```

## Calendário

Datas, locais e horários serão registrados neste índice quando a edição
for aberta. Não reutilizar o calendário de 2026.
