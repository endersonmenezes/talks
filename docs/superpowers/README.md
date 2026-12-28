---
title: "Documentos de trabalho"
created: 2026-12-04
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# Documentos de trabalho

Este diretório guarda documentos que explicam decisões com valor durável para o
repositório. Ele não deve virar um histórico de toda execução agêntica.

## O que versionar

- `specs/`: decisões de produto, formatos, restrições, alternativas e critérios de
  verificação que continuam úteis depois da entrega.
- `plans/`: somente quando o documento também funcionar como runbook durável ou
  registro de uma decisão operacional relevante. Planos históricos já versionados
  permanecem; isso não cria obrigação de publicar novos planos.

## O que não versionar

- Briefs de tarefas, checklists de execução, logs, pacotes de revisão e respostas
  de agentes.
- HTML temporário, perfis de navegador, capturas de tela, textos extraídos de PDF
  e outros artefatos usados apenas na verificação.
- Segredos, RAs, notas, avaliações individuais ou outros dados privados das equipes.

Esses temporários devem permanecer em `.superpowers/sdd/` e ser removidos ao final
do trabalho. Antes de commitar, revisar o conteúdo da spec como se fosse público.

## Nomes

Usar `YYYY-MM-DD-topic.md`, com o assunto em inglês. O conteúdo pode permanecer em
português, seguindo o restante do repositório.
