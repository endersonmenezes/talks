---
title: "Course Closure and Team Ranking — Design"
type: design
status: approved
area: career
project: escola-de-ti
created: 2026-12-04
updated: 2026-12-04
---
# Encerramento do curso e ranking das equipes

## Decisão aprovada

O ranking público de 2026 será ordenado exclusivamente pela **nota final da banca
(A6)** de cada equipe, sem publicar notas individuais ou a média da disciplina.

A6 usa as notas totais dos jurados na cobertura aceita, já consolidada e revisada no
teacher. O pódio é Hospetse (93,0), Jaguara (92,5) e Ergane (83,3).

## Abordagens

- **Nota final da banca — aprovada.** Representa o desempenho das equipes na
  apresentação final, que é o recorte solicitado pelo professor.
- **Média final da disciplina — descartada.** Mistura desempenho individual de A4 e
  altera o significado do ranking.

## Entregáveis

- `classes/2026/team_ranking.md`: ranking acessível com posição, equipe e A6,
  incorporando a arte visual.
- `classes/2026/src/team_ranking.svg`: arte vetorial em fundo escuro, com pódio,
  barras e tipografia legível.
- `classes/2026/src/team_ranking.png`: versão rasterizada para compartilhamento.
- Índices de 2026 atualizados para `status: completed`, com o curso regular marcado
  como encerrado e sem etapas futuras pendentes.

## Regras do ranking

- Exibir somente posição, turma, equipe e A6 com uma casa decimal em formato brasileiro.
- Não incluir membros, RAs, A4, A5, notas individuais ou situações especiais.
- Desempate, se necessário, pelo nome canônico da equipe.
- Preservar os documentos gerais de avaliação e os templates como ativos para reúso.

## Encerramento e privacidade

- O curso regular de 2026 será marcado como concluído.
- A recuperação individual continua em documento próprio no teacher e não altera A6
  nem o ranking das equipes.
- Nenhum arquivo público conterá o CSV de alunos ou dados pessoais privados.

## Verificação

- Recalcular as 15 A6 a partir das consolidações finais e comparar com a arte e o Markdown.
- Conferir ordem decrescente, três primeiros destaques, 15 equipes e ausência de dados individuais.
- Renderizar e inspecionar o SVG/PNG e validar todos os links.
- Criar commit público local sem alterar o gitlink do teacher; push somente com autorização.
