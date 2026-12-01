---
title: "Evaluation 06 — Jury Presentation"
type: evaluation
status: active
area: career
project: escola-de-ti
tags:
  - kind/evaluation
  - area/career
  - project/escola-de-ti
  - status/active
created: 2026-09-07
updated: 2026-12-01
---
# Avaliação 06 — Banca de Apresentação

Apresentação **formal das equipes perante banca de avaliação**, em evento aberto
a convidados e público, no **auditório Dona Etelvina** (UniCesumar). Formato
**pitch + perguntas**, estilo hackathon.

## 👥 Composição da banca

- **Professor Satin** — jurado; docente.
- **Professor Messias** — jurado; docente.
- **Professor Jesus** — jurado; docente.
- **Professor Cassiano** — jurado; docente.
- **Bussola** — jurado convidado; antigo professor.
- **Emanuel Gumiero** — jurado convidado; representante da Evoa Aceleradora.

## 🎯 Formato e tempo oficial

- **As duas turmas usam o mesmo formato**: 10 min de pitch + 8 min de perguntas
  = **18 min por equipe**, mais **1 min para cada troca entre equipes**.
- O bloco de 18 minutos padroniza a experiência das duas turmas. As trocas não
  reduzem o tempo de pitch nem de perguntas.
- **Banca**: seis jurados — quatro docentes e dois convidados, relacionados acima.
  Cada jurado avalia de forma **independente** na [`ficha padronizada`](jury_scorecard.md).
- **Público**: convidados e comunidade; a presença de público não altera a nota.
- **Janela dos dois dias**: **19:00–22:00**, no Auditório Dona Etelvina, Bloco 7.
- Na Turma A, as apresentações e trocas ocupam **19:00–21:31**; a reserva começa
  às 21:31. Na Turma B, terminam às **21:12**, com folga até a reserva das 21:30.
  A reserva fixa final é destinada a setup, atrasos e perguntas adicionais.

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
O professor é jurado **coordenador**: em divergência acima de 2 pontos em um
critério entre jurados, media com o professor (desempate formal). Nota individual
dos membros segue as regras de participação da disciplina (360 + Clockify).

## 🗓️ Calendário das apresentações finais

A ordem foi definida por sorteio reprodutível com a seed **`corinthians`**,
escolhida pelas duas turmas. O comando utilizado foi:

```bash
python3 sorteio.py 2026 corinthians
```

O cabeçalho da execução registrada foi:

```text
Sorteio das equipes — 2026
Seed: corinthians
```

O script está em [`classes/sorteio.py`](../classes/sorteio.py); sua fonte de
equipes é [`classes/2026/teams.md`](../classes/2026/teams.md).

### Turma A — 01/12/2026 (terça)

Oito equipes × 18 min + sete trocas × 1 min = **151 min**. As atividades terminam
às **21:31**, seguidas de **29 min de reserva fixa** até 22:00.

| Slot | Horário | Equipe | Formato |
| ---: | --- | --- | --- |
| 1 | 19:00–19:18 | Nexus Athlete | 10 min pitch + 8 min perguntas |
| — | 19:18–19:19 | Troca de equipes | 1 min |
| 2 | 19:19–19:37 | Limio | 10 min pitch + 8 min perguntas |
| — | 19:37–19:38 | Troca de equipes | 1 min |
| 3 | 19:38–19:56 | Anjo Nexus | 10 min pitch + 8 min perguntas |
| — | 19:56–19:57 | Troca de equipes | 1 min |
| 4 | 19:57–20:15 | Staggy | 10 min pitch + 8 min perguntas |
| — | 20:15–20:16 | Troca de equipes | 1 min |
| 5 | 20:16–20:34 | SAUF-BR | 10 min pitch + 8 min perguntas |
| — | 20:34–20:35 | Troca de equipes | 1 min |
| 6 | 20:35–20:53 | Synapse | 10 min pitch + 8 min perguntas |
| — | 20:53–20:54 | Troca de equipes | 1 min |
| 7 | 20:54–21:12 | Ergane | 10 min pitch + 8 min perguntas |
| — | 21:12–21:13 | Troca de equipes | 1 min |
| 8 | 21:13–21:31 | Vitryne | 10 min pitch + 8 min perguntas |
| — | 21:31–22:00 | Reserva de setup, atrasos e perguntas adicionais | 29 min |

### Turma B — 02/12/2026 (quarta)

Sete equipes × 18 min + seis trocas × 1 min = **132 min**. Há **18 min de folga
operacional** entre 21:12 e 21:30, além da reserva fixa de 30 min até 22:00.

| Slot | Horário | Equipe | Formato |
| ---: | --- | --- | --- |
| 1 | 19:00–19:18 | MindLiner | 10 min pitch + 8 min perguntas |
| — | 19:18–19:19 | Troca de equipes | 1 min |
| 2 | 19:19–19:37 | Jaguara | 10 min pitch + 8 min perguntas |
| — | 19:37–19:38 | Troca de equipes | 1 min |
| 3 | 19:38–19:56 | Busca Peça | 10 min pitch + 8 min perguntas |
| — | 19:56–19:57 | Troca de equipes | 1 min |
| 4 | 19:57–20:15 | LhamaLog | 10 min pitch + 8 min perguntas |
| — | 20:15–20:16 | Troca de equipes | 1 min |
| 5 | 20:16–20:34 | Steely | 10 min pitch + 8 min perguntas |
| — | 20:34–20:35 | Troca de equipes | 1 min |
| 6 | 20:35–20:53 | Hospetse | 10 min pitch + 8 min perguntas |
| — | 20:53–20:54 | Troca de equipes | 1 min |
| 7 | 20:54–21:12 | CromoCard | 10 min pitch + 8 min perguntas |
| — | 21:12–21:30 | Folga operacional | 18 min |
| — | 21:30–22:00 | Reserva de setup, atrasos e perguntas adicionais | 30 min |

## ✅ Registros concluídos

- [x] Composição da banca registrada com seis jurados: quatro docentes e dois convidados.
- [x] Sorteio realizado e ordem das duas turmas preenchida nos slots.
