---
title: "Plan — Arquitetura e Decisões"
type: knowledge
status: done
area: resources
resource: talks
tags:
  - kind/knowledge
  - area/resources
  - resource/talks
  - status/done
created: 2026-09-08
updated: 2026-12-28
---
# Plan — Arquitetura e decisões

> ⚠️ **Pendente de revisão.** Este exemplo ilustra o modelo de avaliação usado em **2026**. A partir de **2027**, a Escola de TI passa a ser uma disciplina **anual em 2 semestres** (1º semestre: teoria e prática; 2º semestre: foco em prática). O sistema de avaliação está **pendente de revisão para o formato anual de 2 semestres a partir de 2027**. O conteúdo abaixo permanece como registro do modelo anterior até a revisão.

## Stack

- **Python 3.11 + FastAPI + uvicorn** (justificativa: rápido de gerar e testar; contrato REST claro).
- Persistência **em memória** com locks simples (não há concorrência real na suíte do professor).

## Estrutura de arquivos a gerar

```
main.py        # app FastAPI, rotas
models.py      # dataclasses Court, Client, Booking
service.py     # regras de negócio (duração, sobreposição, preço)
store.py       # repositório em memória
test_app.py    # testes pytest (refletem tests.md)
```

## Decisões

1. Sobreposição detectada por comparação de intervalos: `start < existing.end and end > existing.start`.
2. Fração de hora arredonda para cima via `math.ceil`.
3. IDs sequenciais simples (int), gerados no repositório.
