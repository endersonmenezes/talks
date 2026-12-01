---
title: "Annual Jury Event Separation — Design"
type: design
status: approved
area: career
project: escola-de-ti
created: 2026-12-01
updated: 2026-12-01
---
# Separação entre regra da avaliação e evento anual

## Intenção

Evitar que critérios duráveis da Avaliação 6 se misturem com dados que mudam a
cada edição e publicar no GitHub o sorteio já realizado em 2026.

## Abordagens

- **Documento anual com URL antiga preservada — aprovado.** Criar
  `classes/2026/final_jury_presentation.md` e manter a Avaliação 6 como regra
  geral com link para o ano. Nenhuma referência deixa de funcionar.
- **Somente publicar o estado atual — descartado.** Atualizaria o sorteio, mas
  continuaria exigindo reescrever regras gerais a cada ano.
- **Mover o arquivo inteiro — descartado.** Quebraria links públicos e privados
  já distribuídos.

## Estrutura

- `evaluation/evaluation_06_jury_presentation.md`: propósito, ficha, critérios,
  independência dos jurados, consolidação e links para edições anuais. Não contém
  nomes, seed, datas, horários ou quantidade de jurados de um ano específico.
- `classes/2026/final_jury_presentation.md`: local, formato, janela, jurados,
  seed `corinthians`, ordem, calendário e registros concluídos de 2026.
- `evaluation/templates/jury_presentation_template.md`: modelo usado para criar
  o evento anual dentro de `classes/<ano>/`.
- Índices públicos e os 15 vínculos das fichas do teacher apontam para o evento
  anual quando apresentam data ou ordem; referências às regras permanecem no
  documento geral.

## Ajustes associados

- Alinhar o resumo de 2026 aos horários oficiais: Turma A até 21:31 e Turma B até
  21:12, sem generalizar uma reserva às 21:30.
- Substituir “o professor é jurado coordenador” por “o docente coordenador da
  disciplina”, sem atribuir esse papel a um jurado não confirmado.
- Acrescentar ao guia de turmas um encerramento curto que remeta ao template.

## Publicação e verificação

- Criar commit público, sem coautoria e sem alterar o gitlink do teacher.
- Fazer push dos quatro commits locais do talks, autorização explícita do usuário,
  e confirmar pelo GitHub que a URL antiga e a nova mostram a separação e o
  sorteio correto.
- Atualizar teacher, commitar, dar push e publicar `v1.17.0`.
- Reproduzir o sorteio, executar seus 9 testes, os 21 testes do coletor e validar
  todos os links relativos afetados. Não alterar notas, jurados, ordem ou horários.
