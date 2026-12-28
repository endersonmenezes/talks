---
title: Escola de TI — Classes 2026
type: index
status: completed
area: career
project: escola-de-ti
tags:
  - kind/index
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/completed
created: 2026-09-07
updated: 2026-12-28
---
# Turmas 2026

Espaço dedicado às turmas de 2026 da disciplina **Escola de TI** (Engenharia de Software, UniCesumar).

**Edição encerrada.** O curso regular foi consolidado em 04/12/2026. A
[recuperação individual](individual_recovery.md) também foi encerrada; o ano
letivo de 2026 está fechado e permanece apenas como histórico público.

## Turmas

| Turma | Equipes | Entrega issue #3 | Nota |
| --- | --- | --- | --- |
| [Turma A](class_a.md) | 8 | ✅ 8/8 | Concluída |
| [Turma B](class_b.md) | 7 | ✅ 7/7 | Concluída |

## Estrutura

```
classes/
├── README.md
├── sorteio.py
├── tests/
│   └── test_sorteio.py
└── 2026/
    ├── README.md
    ├── class_a.md
    ├── class_b.md
    ├── evaluation_05_calendar.md
    ├── final_jury_presentation.md
    ├── final_jury_presentation_promotion.md
    ├── individual_recovery.md
    ├── team_ranking.md
    ├── teams.md
    └── src/
        ├── final_jury_presentation_class_a.png
        ├── final_jury_presentation_class_a.svg
        ├── final_jury_presentation_class_b.png
        ├── final_jury_presentation_class_b.svg
        ├── team_ranking.png
        ├── team_ranking.svg
        └── unicesumar_logo_dark.svg
```

Cada pasta/ano guarda o registro das equipes daquele período. Materiais das equipes (artefatos, relatórios de Clockify, apresentações) devem ser anexados à nota da respectiva turma ou da equipe.

## Diretório das equipes

- [Resumo público das 15 equipes, propósitos e membros](teams.md)
- [Ranking final das equipes pela nota da banca](team_ranking.md)
- [Calendário da Avaliação 5](evaluation_05_calendar.md)
- [Recuperação individual de 2026 — edição encerrada](individual_recovery.md)

## Sorteio das apresentações

O script [`sorteio.py`](../sorteio.py) lê as equipes de `2026/teams.md` e sorteia
a ordem de cada turma separadamente. Para executar:

```bash
cd courses/escola-de-ti/classes
python3 sorteio.py 2026 "banca-final"
```

O mesmo ano e a mesma seed sempre produzem a mesma ordem, inclusive ao executar
o script a partir de outro diretório. Use uma seed diferente para um novo sorteio.

## Resultado das bancas finais

- [Composição dos sete jurados, seed e ordem completa das apresentações](final_jury_presentation.md)
- Seed utilizada pelas duas turmas: `corinthians`.
- O documento da Avaliação 6 preserva os horários, as trocas de 1 minuto e as reservas.

## Divulgação das bancas finais

- [Textos para LinkedIn e WhatsApp](final_jury_presentation_promotion.md)
- Turma A: [arte PNG](src/final_jury_presentation_class_a.png) · [fonte SVG](src/final_jury_presentation_class_a.svg)
- Turma B: [arte PNG](src/final_jury_presentation_class_b.png) · [fonte SVG](src/final_jury_presentation_class_b.svg)
- [Logo UniCesumar para fundo escuro](src/unicesumar_logo_dark.svg)

As artes têm 1200×1500 px. Os textos estão em português; os nomes dos arquivos
seguem o padrão em inglês.

## Atendimentos

A grade antiga de atendimentos a cada 15 minutos foi substituída pela
[Avaliação 5 — calendário oficial](evaluation_05_calendar.md).
Cada apresentação com o professor dura **50 minutos**, incluindo demonstração e
perguntas, com datas, equipes e horários definidos no calendário.

## Calendário

**Concluído**
- 07/10/2026 (qua) — Prova Prática — Avaliação 4 (2 aulas com internet) ✅

**Etapas concluídas (nov/2026)**
- 02/11/2026 (seg) - Todas as equipes deverão comentar uma Issue aberta no repositório `talks` com os artefatos em Git e commitados. Nao importa o formato do arquivo.
- ~~03/11/2026 (ter)~~ — Avaliação 5 **remarcada** — tempestade com rajadas de vento atingiu Maringá na madrugada de 02/11 (sem danos humanos; Defesa Civil Nacional mobilizada — [fonte: gov.br/MDR](https://www.gov.br/mdr/pt-br/noticias/governo-federal-mobilizado-para-ajudar-maringa)). Novas datas: **10, 11, 17 e 18/11** (ter/qua), semana de 23/11 preservada para provas → ver [calendário completo](evaluation_05_calendar.md) (ordem das equipes definida por sorteio).
- nov/2026 — Devolutivas da prova (issue por aluno) + notas da Avaliação 4 fechadas — pré-requisito p/ fechamento do semestre

**Apresentações finais — CONCLUÍDAS ✅**
- **01/12/2026 (ter)** — Banca de Apresentação — Avaliação 6 — **Turma A**, Auditório Dona Etelvina, Bloco 7, 19:00–22:00.
- **02/12/2026 (qua)** — Banca de Apresentação — Avaliação 6 — **Turma B**, Auditório Dona Etelvina, Bloco 7, 19:00–22:00.

> Reserva do auditório e divisão por dia **confirmadas**. Na Turma A, as
> apresentações terminam às 21:31, com reserva das 21:31 às 22:00. Na Turma B,
> terminam às 21:12, com folga até a reserva das 21:30 às 22:00. Cada noite usa
> blocos iguais por equipe, detalhados no
> [calendário da Avaliação 6](final_jury_presentation.md).

Ausências: enderson.candido@unicesumar.edu.br