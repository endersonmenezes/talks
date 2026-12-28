---
title: "Escola de TI — Final Jury Presentation 2027"
type: event
status: draft
area: career
project: escola-de-ti
tags:
  - kind/event
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/draft
created: 2026-12-28
updated: 2026-12-28
---
# Banca final de 2027

> ⚠️ **Pendente de revisão.** Este registro segue o modelo de Avaliação 6 usado
> em 2026. A edição 2027 é anual em 2 semestres, e o sistema de avaliação está
> pendente de revisão para esse formato.

Registro anual preparado para a **Avaliação 6**, com jurados, sorteio e calendário.
Os critérios e a consolidação das notas estão nas
[regras gerais da avaliação](../../evaluation/evaluation_06_jury_presentation.md).

Edição preparada. Substitua os campos `{{...}}` somente se a banca for confirmada
depois da revisão do sistema de avaliação. Não copiar jurados, seed ou ordem de 2026.

## Informações gerais

- **Turma e data:** {{CLASS_AND_DATE}}.
- **Local:** {{LOCATION}}.
- **Janela:** {{START_TIME}}–{{END_TIME}}.
- **Público:** {{AUDIENCE_RULE}}.

## Composição da banca

Todos os integrantes abaixo são jurados. Indicar se são docentes ou convidados.

- {{JUROR_NAME}} — {{JUROR_ORIGIN}}.
- {{JUROR_NAME}} — {{JUROR_ORIGIN}}.

Cada jurado avalia independentemente com a
[ficha padronizada](../../evaluation/jury_scorecard.md). Registrar também a regra de
consolidação e mediação de divergências: {{GRADE_CONSOLIDATION_RULE}}.

## Formato e tempo

- Pitch: {{PITCH_MINUTES}} min por equipe.
- Perguntas: {{QUESTIONS_MINUTES}} min por equipe.
- Troca entre equipes: {{CHANGEOVER_MINUTES}} min.
- Reserva final: {{RESERVE_MINUTES}} min.

Conferir a duração total antes da divulgação:

```text
quantidade de equipes × (pitch + perguntas) + trocas × tempo de troca
```

## Sorteio

O sorteio usa `classes/sorteio.py` e a fonte pública `classes/2027/teams.md`.
Executar a partir de `courses/escola-de-ti/classes/`:

```bash
python3 sorteio.py 2027 "{{SEED}}"
```

- **Seed escolhida ao vivo:** {{SEED}}.
- **Data e responsável pelo registro:** {{DRAW_RECORD}}.
- A mesma combinação de ano e seed deve reproduzir integralmente a ordem abaixo.

## Ordem e calendário por turma

### {{CLASS_NAME}}

| Slot | Horário | Equipe | Formato |
| ---: | --- | --- | --- |
| {{SLOT}} | {{START}}–{{END}} | {{TEAM_NAME}} | {{PITCH_AND_QUESTIONS}} |
| — | {{START}}–{{END}} | Troca de equipes | {{CHANGEOVER_MINUTES}} min |
| — | {{START}}–{{END}} | Reserva ou folga operacional | {{MINUTES}} min |

Repetir a tabela para cada turma, sem preencher equipes antes do sorteio. Depois
do evento, preservar a ordem efetivamente utilizada e registrar eventuais atrasos
ou substituições separadamente.

## Fechamento

- [ ] Composição da banca confirmada.
- [ ] Fichas dos jurados identificadas e consolidadas.
- [ ] Seed e ordem das equipes reproduzidas.
- [ ] Ocorrências e situações especiais registradas.
- [ ] Notas encaminhadas ao repositório privado do docente.
