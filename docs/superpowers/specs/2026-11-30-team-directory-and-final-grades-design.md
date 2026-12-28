---
title: "Diretório de equipes e notas finais — desenho"
created: 2026-11-30
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Diretório de equipes e notas finais — desenho

## Intenção

Organizar a apresentação pública das turmas e preparar o fechamento das notas sem misturar conteúdo público com avaliações privadas.

## Entregas

- `courses/escola-de-ti/classes/2026/teams.md`: resumo em português das 15 equipes, separado por turma, com o propósito do produto, os membros atuais e os identificadores GitHub usados nas provas. Não inclui notas, RAs, diagnósticos, presenças ou pendências técnicas. O caso de Andrei distingue `@SophyazonaToperson64` na prova e `@S7Andrei` no projeto.
- `courses/escola-de-ti/classes/2026/src/`: concentra os quatro arquivos das artes e `unicesumar_logo_dark.svg`. README, textos de divulgação, plano e especificação passam a referenciar os novos caminhos.
- `teacher-escola-ti/data/2026/final_grades.md`: documento privado de fechamento, agrupado por equipe, com nome canônico, login GitHub, qualidade do vínculo e observações de identidade.

## Modelo de notas aprovado

- **Nota individual:** NF da Avaliação 4, extraída da devolutiva individual; em override manual, vale a última decisão registrada.
- **Parte 2:** nota atual da Avaliação 5 atribuída ao membro/equipe, inclusive referências ainda não finais já aceitas para este trabalho.
- **Parte 3:** Avaliação 6, inicialmente em branco para preenchimento após a banca.
- Não calcular média ou NF da disciplina: os pesos globais continuam indefinidos.

## Identidades

Usar os 81 registros de `inscricoes.csv` como roster, com aliases baseados nas fichas e logins. Evitar correspondência apenas por prenome. Em especial:

- MindLiner: Vinicius = `Vexus9146`; Gabriel = `IrinXD`.
- Nexus Athlete: Gabriel Guerra = `gabriel-guerra`, com origem de turma diferente sinalizada.
- Amanda e Fabrício vêm da segunda chamada e assumem a turma indicada pela equipe.
- Felipe Broetto e Thomas aparecem somente no documento privado, com situação especial; não entram como membros atuais no resumo público.
- Divergências de grafia, como André Felipe Ferreira/Ferrari de Azevedo, permanecem sinalizadas para conferência, sem ocultar a ambiguidade.

## Abordagens consideradas

1. **Escolhida:** um resumo público único e um documento privado único, ambos agrupados por equipe. Facilita revisão e mantém uma fonte por contexto.
2. Um arquivo público por equipe: melhor para páginas extensas, mas excessivo para resumos curtos e criaria 15 arquivos adicionais.
3. Somente CSV para as notas: prático para processamento, mas pior para revisar aliases e situações especiais no Obsidian.

## Verificação

- 15 equipes e 81 membros atuais no resumo público.
- 83 linhas no documento privado: 81 vínculos com o roster e duas situações especiais.
- Nenhum login reutilizado sem explicação e nenhuma NF individual ausente para os 81 vínculos.
- Nenhum dado de avaliação no arquivo público.
- Todos os links e imagens funcionam após a mudança para `src/`.
