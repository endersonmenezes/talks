---
title: "Evaluation 06 — Jury Presentation"
type: evaluation
status: draft
area: career
project: escola-de-ti
tags:
  - kind/evaluation
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/draft
created: 2026-09-07
updated: 2026-12-28
---
# Avaliação 06 — Banca de Apresentação

> ⚠️ **Pendente de revisão.** Este documento descreve o sistema de avaliação usado em **2026**. A partir de **2027**, a Escola de TI passa a ser uma disciplina **anual em 2 semestres**: o **1º semestre** combina teoria e prática, e o **2º semestre** tem foco intensivo em prática. O sistema de avaliação está **pendente de revisão para o formato anual de 2 semestres a partir de 2027**. O conteúdo abaixo permanece como registro do modelo anterior até a revisão.

Apresentação **formal das equipes perante banca de avaliação**, em formato
**pitch + perguntas**, estilo hackathon. Datas, local, duração, jurados e ordem
das equipes são registrados no documento de cada edição.

## Edições

- [2026 — jurados, sorteio e calendário das bancas finais](../classes/2026/final_jury_presentation.md)
- [2027 — banca preparada, com campos anuais ainda em placeholder](../classes/2027/final_jury_presentation.md)

## 🎯 Regras gerais

- Todos os integrantes da banca atuam como jurados; docentes e convidados podem
  ser distinguidos na apresentação da composição.
- Cada jurado avalia de forma **independente** na
  [`ficha padronizada`](jury_scorecard.md).
- O evento pode ser aberto a convidados e comunidade; a presença de público não
  altera a nota.
- O documento anual deve explicitar duração do pitch, perguntas, trocas e reserva,
  além da janela total de cada sessão.

## 🧮 Base de Notas — Avaliação 06 (0–100)

A nota da equipe é composta pela **ficha dos jurados** (ver
[`jury_scorecard.md`](jury_scorecard.md)):

| Critério | Pontos |
| --- | --- |
| Problema e impacto | 20 |
| Solução e execução técnica | 25 |
| Demo / funcionamento | 20 |
| Pitch e comunicação | 15 |
| Clareza do processo (artefatos, ADRs, dados de tempo) | 10 |
| Respostas à banca | 10 |

**Consolidação**: média aritmética das fichas dos jurados, critério a critério.
O docente coordenador da disciplina atua como jurado coordenador: em divergência
acima de 2 pontos em um critério entre jurados, realiza a mediação (desempate
formal). Nota individual dos membros segue as regras de participação da
disciplina (360 + Clockify).

## Preparação do próximo ano

Copiar [`templates/jury_presentation_template.md`](templates/jury_presentation_template.md)
para `classes/<ano>/final_jury_presentation.md`, preencher os dados do evento e
adicionar o link na seção **Edições**. O sorteio usa
[`classes/sorteio.py`](../classes/sorteio.py) e o arquivo anual `teams.md`.
