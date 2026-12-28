---
title: DevOps e MLOps Aplicado a Engenharia de Dados
type: index
status: active
area: career
project: devops-mlops-eng-dados
tags:
  - kind/index
  - area/career
  - project/devops-mlops-eng-dados
  - resource/devops
  - resource/mlops
  - resource/data-engineering
  - status/active
created: 2026-04-15
updated: 2026-12-28
---
# DevOps e MLOps Aplicado a Engenharia de Dados

Disciplina para pós-graduação/especialização em Engenharia de Dados, com o apoio da [UNICIVE](https://unicive.com/).
O conteúdo perene — ementa, encontros, avaliação e bibliografia — permanece nesta pasta.
Datas e registros de cada aplicação ficam em [`classes/`](classes/README.md).

**Edições:** [2026 encerrada](classes/2026/README.md) · [2027 preparada](classes/2027/README.md).
**Repositório Base Oficial:** [endersonmenezes/pos-ia-eng-devops](https://github.com/endersonmenezes/pos-ia-eng-devops)

## 📂 Estrutura

| Arquivo                                                            | Descrição                                                                            |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| [`note_devops_mlops_eng_dados.md`](note_devops_mlops_eng_dados.md) | 📋 **Índice / Ementa** — visão geral, objetivos, pré-requisitos, projeto incremental |
| [`note_class_01.md`](note_class_01.md)                             | 📅 **Encontro 1** — Fundamentos DevOps: containers, Podman, Git, IaC                 |
| [`note_class_02.md`](note_class_02.md)                             | 📅 **Encontro 2** — CI, Kubernetes local (Kind), DataOps e data quality              |
| [`note_class_03.md`](note_class_03.md)                             | 📅 **Encontro 3** — MLOps: MLflow, DVC e model serving                               |
| [`note_evaluation.md`](note_evaluation.md)                         | 📊 **Avaliação** — rubrica, pesos, reposição de faltas, bônus                        |
| [`note_bibliography.md`](note_bibliography.md)                     | 📚 **Bibliografia** — 15 livros, 7 papers (DOI), whitepapers, docs oficiais          |
| [`classes/README.md`](classes/README.md)                           | 🗂️ **Guia anual** — preparação, aplicação e fechamento de cada edição               |
| [`classes/2026/README.md`](classes/2026/README.md)                 | 🏫 **Edição 2026 — encerrada** — junho e julho de 2026                               |
| [`classes/2027/README.md`](classes/2027/README.md)                 | 🏫 **Edição 2027 — preparada** — placeholders para a próxima aplicação               |

## 🎯 Formato

- **3 encontros de ~10h** (4h teoria + 4h prática + intervalos)
- **Projeto incremental** via GitHub (pipeline de dados end-to-end)
- **Avaliação 100% prática** — sem prova teórica
- **Ferramentas open source**: Podman, Kind, GitHub Actions, MLflow, DVC
- **Operação do curso**: CI no GitHub Actions e deploy local no Kind via Makefile

## 🧰 Artefatos-base esperados

- **Repositório-template da turma** ([pos-ia-eng-devops](https://github.com/endersonmenezes/pos-ia-eng-devops)) com scaffolding do projeto e TODOs para realizar.
- **Dataset-base ou API recomendada** para os labs
- **Template de ADR** para documentar decisões técnicas
- **Kit local de operação** com workflow de CI, manifests `k8s/` e `Makefile`

## 🗺️ Mapa de Navegação

```
devops-ai-eng-dados/
├── README.md                         ← você está aqui (índice)
├── note_devops_mlops_eng_dados.md    ← ementa e visão geral
├── note_class_01.md                  ← Encontro 1
├── note_class_02.md                  ← Encontro 2
├── note_class_03.md                  ← Encontro 3
├── note_evaluation.md                ← método de avaliação
├── note_bibliography.md              ← referências
└── classes/
    ├── README.md                     ← guia anual
    ├── 2026/README.md                ← edição encerrada
    └── 2027/README.md                ← edição preparada
```

O arquivo `note_devops_mlops_eng_dados.md` é o ponto de entrada — contém links Markdown relativos para todas as outras notas.
