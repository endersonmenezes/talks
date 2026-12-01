---
title: "Final Jury Record and Annual Handoff — Design"
type: design
status: approved
area: career
project: escola-de-ti
created: 2026-12-01
updated: 2026-12-01
---
# Registro da banca final e preparação do próximo ano

## Intenção

Registrar a ordem efetivamente sorteada e a composição da banca de 2026, corrigir
referências desatualizadas e deixar um caminho curto para repetir o modelo em
2027 sem apagar evidências nem quebrar a operação existente.

## Registros aprovados

- Seed executada e reproduzida: `corinthians`. A forma `corinthias` no relato é
  tratada como erro de digitação, pois não corresponde ao comando apresentado.
- Turma A: Nexus Athlete, Limio, Anjo Nexus, Staggy, SAUF-BR, Synapse, Ergane e
  Vitryne.
- Turma B: MindLiner, Jaguara, Busca Peça, LhamaLog, Steely, Hospetse e CromoCard.
- Banca: professores Satin, Messias, Jesus e Cassiano; convidado Bussola, antigo
  professor; convidado Emanuel Gumiero, representante da Evoa Aceleradora.

## Abordagens

- **Reorganização mínima e sustentável — aprovada.** Completar os documentos de
  2026, criar guias anuais e corrigir inconsistências sem mover avaliações,
  relatórios ou evidências.
- **Reorganização estrutural profunda — descartada.** Mover avaliações e saídas
  de correção para novas hierarquias por ano aumentaria o risco em links e
  scripts sem benefício proporcional.

## Talks público

- Preencher `evaluation/evaluation_06_jury_presentation.md` com seed, banca,
  equipes e horários, retirando as pendências já concluídas.
- Atualizar os índices da disciplina e das turmas com links para o resultado e
  nomes atuais das equipes; remover versões fixas dos submódulos para evitar
  referências desatualizadas.
- Criar `classes/README.md` com a convenção anual `classes/<ano>/`, formato de
  `teams.md`, comando do sorteio e checklist de encerramento.
- Criar `evaluation/templates/jury_presentation_template.md`, sem dados de 2026,
  para copiar no próximo ano; a ficha `jury_scorecard.md` permanece genérica e no
  mesmo local.
- Preservar os textos de divulgação como registro das mensagens enviadas antes
  do sorteio, sem reescrevê-los retroativamente.
- Criar commits locais sem coautoria; não fazer push nem incluir o ponteiro do
  teacher nos commits de conteúdo.

## Teacher privado

- Registrar ordem e banca em `data/2026/equipes/README.md` e atualizar o guia
  `AGENTS.md` dessa pasta.
- Corrigir o acesso ao MindLiner-Mobile no índice, no quadro e em
  `repos/snapshots.json`, usando o hash e os metadados do clone já existente.
- Criar `templates/annual_course_checklist.md` com o fluxo anual público/privado,
  os documentos reutilizáveis, os cortes de evidências e o fechamento de notas.
- Ligar o checklist e o template de pré-banca no README principal do teacher.
- Não alterar notas, devolutivas, clones, snapshots de código ou o corte da
  Avaliação 5. Não apagar relatórios versionados ou saídas que sirvam como
  evidência.

## Limpeza e verificação

- Apagar somente `teacher-escola-ti/repos/.DS_Store`, arquivo ignorado gerado pelo
  sistema operacional. Manter `tmp/`, `repos/` e `correcao/saidas/` enquanto
  contiverem evidências ou trabalho local útil.
- Reexecutar o sorteio com `corinthians` e comparar toda a ordem e todos os
  horários com os documentos.
- Rodar os testes do sorteio e os testes/coletores aplicáveis do teacher sem
  modificar entradas reais.
- Conferir JSON, links relativos Markdown, referências às releases e diff.
- Commitar e publicar release privada `v1.16.0`; o talks público permanece sem
  push, para revisão do usuário.
