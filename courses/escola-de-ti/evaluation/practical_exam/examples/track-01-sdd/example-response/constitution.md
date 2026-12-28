---
title: "Constitution — Regras Persistentes do Projeto"
type: knowledge
status: done
area: resources
resource: talks
tags:
  - kind/knowledge
  - area/resources
  - resource/talks
  - status/done
created: 2026-09-07
updated: 2026-12-28
---
# Constitution — Regras persistentes do projeto

> ⚠️ **Pendente de revisão.** Este exemplo ilustra o modelo de avaliação usado em **2026**. A partir de **2027**, a Escola de TI passa a ser uma disciplina **anual em 2 semestres** (1º semestre: teoria e prática; 2º semestre: foco em prática). O sistema de avaliação está **pendente de revisão para o formato anual de 2 semestres a partir de 2027**. O conteúdo abaixo permanece como registro do modelo anterior até a revisão.

1. Código e identificadores em **inglês**; documentação em português.
2. API REST: recursos no plural (`/courts`, `/clients`, `/bookings`), JSON em camelCase.
3. Framework: **Python + FastAPI**; persistência em memória (dict/indexed structures) — banco não é exigido.
4. Testes com **pytest**; cada regra de negócio deve ter ao menos um teste de borda.
5. Sem dependências além de `fastapi`, `uvicorn` e `pytest`.
