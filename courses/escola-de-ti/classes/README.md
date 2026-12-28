---
title: "Escola de TI — Classes"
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
created: 2026-12-01
updated: 2026-12-28
---
# Turmas por ano

Cada ano possui uma pasta `classes/<ano>/` com o índice, as turmas e o resumo
público das equipes. O script [`sorteio.py`](sorteio.py) fica na raiz de
`classes/` e pode ser reutilizado sem alteração.

## Anos

- [2026](2026/README.md) — edição encerrada: 2 turmas, 15 equipes, banca final, [ranking das equipes](2026/team_ranking.md) e [recuperação individual](2026/individual_recovery.md) concluída.
- [2027](2027/README.md) — edição anual preparada em 2 semestres: 1º semestre com teoria e prática, 2º semestre com foco em prática; placeholders sem equipes, notas ou calendário preenchidos. O [sistema de avaliação](../evaluation/README.md) está pendente de revisão para esse formato.

## Preparar um novo ano

1. Criar `classes/<ano>/teams.md` com `## Turma A` e `## Turma B`; cada equipe
   deve ter um título `### Nome da Equipe`. Manter nesse arquivo somente dados
   públicos, como propósito, membros e contas do GitHub já autorizadas.
2. Criar `<ano>/README.md` e os registros das turmas. A partir de 2027, a
   edição é anual em 2 semestres: documentar o 1º semestre (teoria e prática)
   e o 2º semestre (foco em prática). Copiar calendários, recuperação ou banca
   somente depois que o sistema de avaliação revisado confirmar esses
   instrumentos. Não copiar nomes, equipes, seeds, notas ou rankings de um
   ano anterior.
3. Testar a leitura e realizar o sorteio:

   ```bash
   cd courses/escola-de-ti/classes
   python3 sorteio.py <ano> "<seed escolhida ao vivo>"
   ```

4. Guardar no documento anual o ano, a seed exata e a ordem impressa. Para a
   banca final, copiar `evaluation/templates/jury_presentation_template.md` para
   `classes/<ano>/final_jury_presentation.md`, preencher seus campos e ligar o
   resultado na seção “Edições” da Avaliação 6.
5. Executar `python3 -m unittest discover -s courses/escola-de-ti/classes/tests -v`
   a partir da raiz do repositório antes de publicar alterações no script ou na
   fonte de equipes usada pelos testes.

## Encerrar o ano

- [ ] Confirmar que a seed e a ordem utilizadas estão no documento anual.
- [ ] Conferir jurados, fichas, ocorrências e consolidação pelo template da banca.
- [ ] Encaminhar notas somente ao teacher privado e revisar os links públicos.
- [ ] Preservar o documento do ano como histórico e preparar a próxima pasta sem
      reescrever as regras gerais da avaliação.

## Estrutura

```text
classes/
├── README.md
├── sorteio.py
├── tests/
│   └── test_sorteio.py
├── 2026/                          ← edição encerrada
│   ├── README.md
│   ├── class_a.md
│   ├── class_b.md
│   ├── evaluation_05_calendar.md
│   ├── final_jury_presentation.md
│   ├── individual_recovery.md
│   ├── team_ranking.md
│   ├── teams.md
│   └── src/
└── 2027/                          ← edição anual preparada, 2 semestres
    ├── README.md
    ├── semester_1.md
    ├── semester_2.md
    ├── class_a.md
    ├── class_b.md
    ├── evaluation_05_calendar.md
    ├── final_jury_presentation.md
    ├── individual_recovery.md
    ├── team_ranking.md
    └── teams.md
```

Não mover dados privados, notas ou relatórios do teacher para esta árvore pública.
