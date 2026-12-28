---
title: Escola de TI — Overview
type: note
status: active
area: career
project: escola-de-ti
tags:
  - kind/note
  - area/career
  - project/escola-de-ti
  - status/active
created: 2026-09-07
updated: 2026-12-28
---
# Escola de TI — Visão Geral

## Contexto

Disciplina do curso de **Engenharia de Software** da **UniCesumar**, organizada em edições documentadas na pasta `classes/`.
O objetivo é simular o **dia a dia de trabalho** e a **organização de um projeto** de software,
com trabalho **em equipes**, do planejamento até a entrega de código.

A partir de **2027**, a disciplina é **anual e dividida em 2 semestres**: o
1º semestre combina teoria e prática, e o 2º semestre tem foco intensivo em
prática. O [sistema de avaliação](evaluation/README.md) está pendente de
revisão para esse formato.

## Filosofia

- Ferramentas e metodologias indicadas pelo professor são **sempre sugestões**.
- As equipes são **desafiadas a resolverem e explorarem seus próprios problemas**,
  avaliando trade-offs e justificando decisões (idealmente via ADRs).

## 🧩 Artefatos Exigidos por Fase

### Planejamento
- [ ] Especificação de caso de uso
- [ ] Diagrama de caso de uso
- [ ] Diagrama de entidade e relacionamento (DER)
- [ ] Diagrama de classes
- [ ] Diagrama de atividades
- [ ] Protótipo de alta fidelidade no Figma
### Pré-código
- [ ] Consolidação de ADRs (Architecture Decision Records)
### Código
- [ ] Backend da solução
- [ ] Frontend da solução
- [ ] DevOps (se aplicável)
- [ ] Processo de desenvolvimento da equipe (gestão do SDLC: fluxo de trabalho, estratégia de branches, CI, definition of done) — a equipe define e justifica via ADR
- [ ] *(desafio opcional)* Especificações que guiam a implementação (Spec-Driven Development) — ver [note_sdlc_spec_driven](note_sdlc_spec_driven.md)

## 🗓️ Fluxo da Disciplina

A partir de **2027**, a Escola de TI é um curso **anual em 2 semestres**, com
acompanhamento da turma ao longo do ano inteiro. O detalhe de cada edição fica
em [`classes/`](classes/README.md); o formato preparado para 2027 está em
[`classes/2027/`](classes/2027/README.md).

1. **1º semestre — teoria e prática.** A turma combina fundamentação
   (planejamento, modelagem, decisões e processo) com trabalho prático no
   projeto. Ver [Semestre 1](classes/2027/semester_1.md).
2. **2º semestre — foco intenso em prática e projeto real.** O semestre
   concentra o trabalho na prática: implementação, integração, evidências e
   entrega do projeto das equipes. Ver [Semestre 2](classes/2027/semester_2.md).
3. **Encerramento da edição.** Datas, turmas, equipes, bancas e rankings
   permanecem nos arquivos anuais. O [sistema de avaliação](evaluation/README.md)
   continua pendente de revisão para este formato.

A edição 2026 permanece como registro do modelo anterior em
[`classes/2026/`](classes/2026/README.md).

## 🔗 Ligações

- Avaliações: ver pasta `evaluation/`
- **exam-escola-ti** (sistema de provas: template único + pasta do ano
  via issueops — as provas entram como `exams/<ano>/<track>/` no dia da prova):
  `evaluation/exam-escola-ti/` (submódulo)
- **teacher-escola-ti** (material do docente — repo privado): `evaluation/teacher-escola-ti/` (submódulo)
- Bibliografia: ver [`note_bibliography.md`](note_bibliography.md)
