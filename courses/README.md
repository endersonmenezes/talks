---
title: "Cursos universitários"
type: index
status: active
area: career
tags:
  - kind/index
  - area/career
  - resource/teaching
  - status/active
created: 2026-12-28
updated: 2026-12-28
---
# Cursos universitários

Índice das disciplinas de graduação e pós-graduação mantidas neste repositório.
O padrão oficial separa o **conteúdo perene** do curso dos **registros anuais**
de cada edição.

## Cursos

| Curso | Nível | Pasta | Edições |
| --- | --- | --- | --- |
| [Escola de TI](escola-de-ti/README.md) | Graduação · Engenharia de Software · UniCesumar · anual em 2 semestres a partir de 2027 | [`escola-de-ti/`](escola-de-ti/README.md) | [2026 encerrada](escola-de-ti/classes/2026/README.md) · [2027 preparada](escola-de-ti/classes/2027/README.md) |
| [DevOps, IA e Engenharia de Dados](devops-ai-eng-dados/README.md) | Pós-graduação · Engenharia de Dados · UNICIVE | [`devops-ai-eng-dados/`](devops-ai-eng-dados/README.md) | [2026 encerrada](devops-ai-eng-dados/classes/2026/README.md) · [2027 preparada](devops-ai-eng-dados/classes/2027/README.md) |

## Padrão oficial de pastas

Cada curso universitário usa esta árvore:

```text
courses/<curso>/
├── README.md                 ← índice perene do curso
├── note_*.md                 ← ementa, encontros, bibliografia e notas de apoio
├── evaluation/               ← regras e critérios, quando o curso tiver pasta própria
└── classes/
    ├── README.md             ← guia anual: preparar e encerrar cada edição
    ├── <ano>/                ← somente arquivos únicos daquele ano
    │   └── README.md
    └── ...
```

### O que fica perene

- Índice do curso, ementa, encontros, bibliografia e regras de avaliação.
- Na Escola de TI, a partir de 2027 o curso é anual em 2 semestres; o sistema
  de avaliação permanece em `evaluation/` e está pendente de revisão para esse formato.
- Modelos reutilizáveis, exemplos didáticos e scripts compartilhados.
- Links para sistemas de prova e materiais privados, sem copiar o conteúdo
  privado para a árvore pública.

### O que fica em `classes/<ano>/`

- Datas, turmas, equipes, calendários, seeds, bancas e rankings da edição.
- Recuperações, avisos e fechamentos que só valem para aquele ano.
- Placeholders enquanto a edição estiver apenas preparada.

Não copiar nomes de alunos, equipes, notas ou seeds de um ano para o seguinte.

## Frontmatter

Todo Markdown público usa as chaves em inglês do cofre:

- `title`, `type`, `status`, `area`, `tags`, `created`, `updated`
- `project` com o slug do curso
- `status`: `active` no conteúdo perene, `draft` na edição preparada,
  `completed` na edição encerrada, `template` nos modelos

A prosa permanece em português. Tags seguem o vocabulário em inglês
(`kind/index`, `status/active`, `resource/teaching`).

## Nomes

- Pastas de curso em kebab-case: `escola-de-ti`, `devops-ai-eng-dados`.
- Anos com quatro dígitos: `classes/2026/`, `classes/2027/`.
- Índices anuais em `README.md`.
- Links internos sempre relativos, para o GitHub renderizar a navegação.

## Ciclo anual

1. **Preparar.** Criar `classes/<ano>/` a partir do guia do curso, com
   placeholders e sem dados do ano anterior.
2. **Abrir.** Preencher turmas, calendário e links operacionais da edição.
3. **Conduzir.** Atualizar somente os arquivos anuais enquanto a edição ocorre.
4. **Encerrar.** Marcar a edição como `completed`, preservar o histórico e
   preparar a pasta do ano seguinte.
5. **Revisar o perene.** Alterar ementa, rubrica ou bibliografia só quando a
   regra do curso mudar, nunca para registrar um fato de um único ano.

O guia de cada curso detalha o checklist local:

- [Escola de TI — turmas por ano](escola-de-ti/classes/README.md)
- [DevOps, IA e Engenharia de Dados — edições por ano](devops-ai-eng-dados/classes/README.md)

Voltar ao [índice geral](../README.md).
