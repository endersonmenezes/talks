---
title: "Exemplo — Carreira 02 (Debugging em Camadas)"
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
# Exemplo — Carreira 02 (Debugging em camadas)

> ⚠️ **Pendente de revisão.** Este documento descreve o sistema de avaliação usado em **2026**. A partir de **2027**, a Escola de TI passa a ser uma disciplina **anual em 2 semestres**: o **1º semestre** combina teoria e prática, e o **2º semestre** tem foco intensivo em prática. O sistema de avaliação está **pendente de revisão para o formato anual de 2 semestres a partir de 2027**. O conteúdo abaixo permanece como registro do modelo anterior até a revisão.

Arquivos:

| Arquivo | O que é |
| --- | --- |
| `DebugExample.java` | 1 arquivo Java com **5 erros propositais** — a camada "compilação" em miniatura |
| `answer_key.md` | Tabela erro→correção + **jornada de debug em 4 rodadas, verificada com `javac` real** (sintaxe → semântica → fluxo → execução) |
| `Dockerfile.example` + `compose-example.yaml` | O mesmo exemplo dentro do ciclo de vida do container — `compose build` falha como a camada 1 falha na prova real |
| `example-container.md` | Como o container é a **interface de inserção de erros** na prova real: camada do erro → comando → sintoma |

O que a prova real adiciona: app Spring Boot + React distribuída em Compose, com erros
nas 3 camadas (compilação, configuração, startup) — ver a Base de Notas em
[evaluation_04_practical_exam.md](../../../evaluation_04_practical_exam.md).

> ⚠️ Exemplo de formato: o projeto, os erros e os valores da prova real são diferentes.
