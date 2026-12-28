---
title: "Evaluation — Jury Presentation {{YEAR}}"
type: template
status: template
area: career
project: escola-de-ti
created: 2026-12-01
updated: 2026-12-28
---
# Avaliação — Banca de Apresentação {{YEAR}}

> ⚠️ **Pendente de revisão.** Este documento descreve o sistema de avaliação usado em **2026**. A partir de **2027**, a Escola de TI passa a ser uma disciplina **anual em 2 semestres**: o **1º semestre** combina teoria e prática, e o **2º semestre** tem foco intensivo em prática. O sistema de avaliação está **pendente de revisão para o formato anual de 2 semestres a partir de 2027**. O conteúdo abaixo permanece como registro do modelo anterior até a revisão.

> Modelo público. Copiar para `classes/<ano>/final_jury_presentation.md`,
> substituir todos os campos `{{...}}`, revisar os tempos e remover esta
> orientação. Vincular o resultado em `evaluation_06_jury_presentation.md`.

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
[ficha padronizada]({{SCORECARD_LINK}}). Registrar também a regra de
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

O sorteio usa `classes/sorteio.py` e a fonte pública `classes/{{YEAR}}/teams.md`.
Executar a partir de `courses/escola-de-ti/classes/`:

```bash
python3 sorteio.py {{YEAR}} "{{SEED}}"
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
