---
title: "Annual Documents Organization — Design"
type: design
status: approved
area: career
project: escola-de-ti
created: 2026-12-04
updated: 2026-12-04
---
# Organização dos documentos anuais

## Intenção

Separar regras reutilizáveis da disciplina dos dados operacionais de 2026, para que
2027 possa ser criado sem reescrever calendários ou referências específicas.

## Achados

- `evaluation_05_calendar.md` contém datas, equipes, ordem e pendências específicas.
- `individual_recovery_2026.md` contém tema, track e links da edição 2026.
- `note_escola_de_ti.md` fixa o ano e a quantidade de turmas, apesar de ser uma visão geral.
- As demais avaliações, regras, bibliografia e exemplos são reutilizáveis; metadados
  de criação em 2026 não exigem movimentação.

## Abordagens

- **Mover os dois documentos anuais — aprovado.** Mantém o conteúdo completo e a
  estrutura simples, com atualização dos links e referências.
- **Manter recuperação genérica — descartado.** Exigiria separar tema, links e
  instruções da edição sem ganho claro.

## Movimentações

- `evaluation/evaluation_05_calendar.md` → `classes/2026/evaluation_05_calendar.md`.
- `evaluation/individual_recovery_2026.md` → `classes/2026/individual_recovery.md`.
- Atualizar links na avaliação geral, índices, classes e no guia privado da track.
- Atualizar as 15 fichas de equipes que citam o calendário.
- Generalizar a visão geral e ensinar o guia anual a copiar os documentos para o novo ano.

## Regras

- Preservar conteúdo e histórico; não alterar notas ou avaliações.
- Calendário de 2026 marcado como concluído, com pendências fechadas.
- Recuperação individual continua separada e não vira concluída automaticamente.
- Commit público local sem push e sem alterar o gitlink do teacher.
- Teacher recebe commit e release incremental para a referência atualizada.

## Verificação

- Nenhuma referência ativa aponta para os caminhos antigos.
- Links relativos dos arquivos movidos e de todos os documentos afetados resolvem.
- Conteúdo do calendário e da recuperação é preservado.
- Testes do sorteio e do teacher continuam aprovados.
