---
title: "Escola de TI — Final Jury Presentation 2026"
type: event
status: completed
area: career
project: escola-de-ti
tags:
  - kind/event
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/completed
created: 2026-12-01
updated: 2026-12-04
---
# Banca final de 2026

Registro anual da **Avaliação 6**, com jurados, sorteio e calendário. Os critérios
e a consolidação das notas estão nas
[regras gerais da avaliação](../../evaluation/evaluation_06_jury_presentation.md).

## Formato e local

Apresentação formal das equipes perante a banca, em evento aberto a convidados e
público, no **auditório Dona Etelvina, Bloco 7, UniCesumar**. Formato **pitch +
perguntas**, estilo hackathon.

- As duas turmas usam **10 min de pitch + 8 min de perguntas = 18 min por equipe**,
  mais **1 min para cada troca entre equipes**.
- Cada jurado avalia independentemente pela
  [ficha padronizada](../../evaluation/jury_scorecard.md).
- A presença de público não altera a nota.
- A janela dos dois dias é **19:00–22:00**. A reserva final é destinada a setup,
  atrasos e perguntas adicionais.

## Jurados

Todos os sete integrantes são jurados:

- **Professor Satin** — jurado; docente.
- **Professor Messias** — jurado; docente.
- **Professor Jesus** — jurado; docente.
- **Professor Cassiano** — jurado; docente.
- **Bussola** — jurado convidado; antigo professor.
- **Emanuel Gumiero** — jurado convidado; representante da Evoa Aceleradora.
- **Vinicius Hauser** — jurado convidado; representante da Evoa Aceleradora.

## Sorteio das apresentações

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

O script está em [`classes/sorteio.py`](../sorteio.py); sua fonte de equipes é
[`teams.md`](teams.md).

## Turma A — 01/12/2026 (terça)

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

## Turma B — 02/12/2026 (quarta)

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

## Registros concluídos

- [x] Composição registrada com sete jurados: quatro docentes e três convidados.
- [x] Sorteio realizado e ordem das duas turmas preenchida nos slots.
