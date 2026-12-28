---
title: Escola de TI
type: index
status: active
area: career
project: escola-de-ti
tags:
  - kind/index
  - area/career
  - project/escola-de-ti
  - resource/teaching
  - status/active
created: 2026-09-07
updated: 2026-12-28
---
# Escola de TI

Disciplina do curso de **Engenharia de Software** da **UniCesumar**.
Simula o dia a dia de trabalho e a organização de um projeto de software, desenvolvido **em equipes**.

A partir de **2027**, o curso é **anual (2 semestres)**: o professor acompanha a
turma o ano inteiro. O **1º semestre** combina teoria e prática; o **2º semestre**
tem foco intensivo em prática. O [sistema de avaliação](evaluation/README.md)
está **pendente de revisão** para esse formato.

O conteúdo perene — visão geral, avaliações, bibliografia e exemplos — permanece
nesta pasta. Datas, turmas, equipes e resultados de cada edição ficam em
[`classes/`](classes/README.md).

**Edições:** [2026 encerrada](classes/2026/README.md) · [2027 preparada — anual, 2 semestres](classes/2027/README.md).

## 🎯 Filosofia da Disciplina

- A indicação de ferramentas e metodologias é sempre uma **sugestão**.
- Os alunos são **desafiados a resolverem e explorarem seus próprios problemas**, como em um time real.

## 📂 Estrutura

| Arquivo | Descrição |
| --- | --- |
| [`note_escola_de_ti.md`](note_escola_de_ti.md) | 📋 **Visão Geral** — contexto, filosofia e artefatos exigidos por fase |
| [`note_sdlc_spec_driven.md`](note_sdlc_spec_driven.md) | 🔄 **SDLC + Spec-Driven Development** — nota de apoio para a fase de código |
| [`note_bibliography.md`](note_bibliography.md) | 📚 **Bibliografia** — 24 livros, 4 papers (DOI), artigos/guias oficiais e docs de ferramentas |
| [`evaluation/README.md`](evaluation/README.md) | 📊 **Sistema de avaliação** — índice do modelo 2026, pendente de revisão para 2027 |
| [`evaluation/evaluation_01_artifacts.md`](evaluation/evaluation_01_artifacts.md) | 📊 **Avaliação 1** — Artefatos (sem nota direta — base e alavanca das demais avaliações) |
| [`evaluation/evaluation_02_peer_review_360.md`](evaluation/evaluation_02_peer_review_360.md) | 📊 **Avaliação 2** — Avaliação 360 (formulários quinzenais via WhatsApp) |
| [`evaluation/evaluation_03_clockify.md`](evaluation/evaluation_03_clockify.md) | 📊 **Avaliação 3** — Relatórios do Clockify (tempo × retorno, marco de 1000h/equipe) |
| [`evaluation/evaluation_04_practical_exam.md`](evaluation/evaluation_04_practical_exam.md) | 📊 **Avaliação 4** — Prova Prática (3 carreiras: SDD, Debugging, CRUD com juiz de testes) |
| [`evaluation/evaluation_05_presentation.md`](evaluation/evaluation_05_presentation.md) | 📊 **Avaliação 5** — Apresentação com o professor (60% grupo / 40% direcionadas) |
| [`evaluation/question_bank_evaluation_05.md`](evaluation/question_bank_evaluation_05.md) | ❓ **Banco de questões de exemplo** (estudo para a Avaliação 5) |
| [`evaluation/evaluation_06_jury_presentation.md`](evaluation/evaluation_06_jury_presentation.md) | 📊 **Avaliação 6** — regras gerais, critérios e links para as bancas de cada ano |
| [`evaluation/jury_scorecard.md`](evaluation/jury_scorecard.md) | 🏆 **Ficha dos jurados** (estilo hackathon) |
| [`evaluation/templates/jury_presentation_template.md`](evaluation/templates/jury_presentation_template.md) | 🧩 **Modelo anual da banca** — jurados, sorteio, horários e fechamento |
| [`evaluation/exam-escola-ti/`](evaluation/exam-escola-ti/) | 🧪 **Sistema de provas** (submódulo público) — template único + pastas de ano `exams/<ano>/<track>/` via issueops |
| [`evaluation/teacher-escola-ti/`](evaluation/teacher-escola-ti/) | 🔒 **Material do docente** (submódulo privado) — decisões, riscos, roteiros, **suítes escondidas** (`suites/<ano>/<track>/`) e guia de correção |
| [`classes/README.md`](classes/README.md) | 🗂️ **Guia anual** — estrutura das turmas, sorteio reprodutível e ciclo de abertura/fechamento |
| [`classes/2026/README.md`](classes/2026/README.md) | 🏫 **Turmas 2026 — edição encerrada** — 2 turmas, 15 equipes, banca, ranking e recuperação concluída |
| [`classes/2026/individual_recovery.md`](classes/2026/individual_recovery.md) | 🧭 **Recuperação individual 2026** — registro histórico da prova prática de 7 dias + entrevista presencial |
| [`classes/2026/team_ranking.md`](classes/2026/team_ranking.md) | 🏆 **Ranking das equipes 2026** — classificação visual pela nota final da banca (A6) |
| [`classes/2027/README.md`](classes/2027/README.md) | 🏫 **Turmas 2027 — edição anual preparada** — 2 semestres, com placeholders de ementa e avaliação |
| [`classes/2027/semester_1.md`](classes/2027/semester_1.md) | 📘 **2027 — 1º semestre** — teoria e prática; ementa e calendário a definir |
| [`classes/2027/semester_2.md`](classes/2027/semester_2.md) | 📗 **2027 — 2º semestre** — foco em prática; ementa e calendário a definir |

## 🗺️ Mapa de Navegação

Visão geral da árvore — contexto para quem (ou o que) for explorar a pasta:

```
escola-de-ti/
├── README.md                    ← você está aqui (índice)
├── note_escola_de_ti.md         ← visão geral: filosofia, fases e artefatos exigidos
├── note_sdlc_spec_driven.md     ← apoio de conteúdo: SDLC + Spec-Driven Development
├── note_bibliography.md         ← bibliografia (livros, papers, docs de ferramentas)
│
└── evaluation/                  ← regras, critérios e métodos de avaliação;
                                   documentos operacionais anuais ficam em classes/<ano>/
                                   modelo 2026 pendente de revisão para o formato anual de 2027
    ├── README.md              ← índice do sistema de avaliação
    ├── evaluation_01..06      ← 6 métodos de avaliação (notas e regras de cada um)
    ├── question_bank_evaluation_05.md  ← questões de exemplo (estudo p/ Avaliação 5)
    ├── jury_scorecard.md          ← ficha hackathon dos jurados (Avaliação 6)
    ├── templates/                 ← modelos públicos reutilizáveis por ano
    ├── exam-escola-ti/            ← (submódulo público) sistema de provas:
    │                                template único + exams/<ano>/<track>/ (overlay no dia da prova)
    ├── teacher-escola-ti/         ← (submódulo privado) material do docente:
    │                                decisões, suítes escondidas, guia de correção
    │
    └── practical_exam/examples/  ← exemplos executáveis da Avaliação 4 (prova prática)
        ├── track-01-sdd/     ← prova de Spec-Driven Development
        │   ├── example-problem.md     ← enunciado de exemplo (formato, não é a prova real)
        │   ├── example-response/       ← markdowns de spec escritos por "aluno" exemplo
        │   ├── example-generated-code/  ← código gerado por agentes a partir dos specs
        │   └── example-tests/         ← suíte do professor + compose (correção containerizada)
        ├── track-02-debugging/   ← prova de debugging (Java; repo com erros, gabarito, containers)
        └── track-03-crud/    ← prova de CRUD com juiz de testes (suíte pública + implementação de referência)

classes/                           ← registros anuais e sorteio reprodutível
├── README.md                      ← guia para preparar e encerrar cada ano
├── sorteio.py                     ← CLI com seed, separada por turma
├── 2026/                          ← edição encerrada
│   ├── teams.md                   ← propósitos e membros das 15 equipes
│   ├── evaluation_05_calendar.md  ← calendário das apresentações ao professor
│   ├── final_jury_presentation.md ← jurados, sorteio e calendário de 2026
│   ├── individual_recovery.md     ← recuperação individual de 2026
│   ├── team_ranking.md            ← ranking final das equipes pela A6
│   ├── class_a.md                 ← 8 equipes da Turma A
│   └── class_b.md                 ← 7 equipes da Turma B
└── 2027/                          ← edição anual preparada, 2 semestres
    ├── README.md
    ├── semester_1.md              ← 1º semestre: teoria e prática
    ├── semester_2.md              ← 2º semestre: foco em prática
    ├── teams.md
    ├── class_a.md
    ├── class_b.md
    ├── evaluation_05_calendar.md
    ├── final_jury_presentation.md
    ├── individual_recovery.md
    └── team_ranking.md
```

**Para agents:** o material é 100% Markdown + exemplos de código executáveis. Os arquivos de avaliação (`evaluation_0X`) registram o modelo usado em 2026 e estão pendentes de revisão para 2027; os exemplos em `practical_exam/examples/` ilustram o formato e **não refletem os problemas reais da prova** — as provas reais são publicadas como `exams/<ano>/<track>/` no submódulo `exam-escola-ti` **apenas no dia da prova**.

> ⚖️ **Composição final de 2026:** A4, A5 e A6 tiveram igual peso na média aritmética da disciplina. A edição 2026 foi encerrada com as três avaliações consolidadas e com a recuperação individual fechada. A edição 2027 é anual, em 2 semestres, e o sistema de avaliação está pendente de revisão.
