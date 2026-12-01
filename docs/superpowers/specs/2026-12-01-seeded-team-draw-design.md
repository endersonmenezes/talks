---
title: "Seeded Team Draw — Design"
type: design
status: approved
area: career
project: escola-de-ti
created: 2026-12-01
updated: 2026-12-01
---
# Sorteio reprodutível das equipes

## Intenção

Permitir o sorteio ao vivo da ordem das equipes nas bancas finais, com resultado
repetível para auditoria: o mesmo ano e a mesma seed devem sempre produzir a
mesma ordem, separada entre Turma A e Turma B.

## Objetivos e limites

- Executar `python3 sorteio.py 2026 seed` a partir de
  `courses/escola-de-ti/classes/`.
- Ler as equipes da fonte pública já existente em `<ano>/teams.md`, sem duplicar
  nomes ou cadastros no código.
- Reconhecer as seções `## Turma A` e `## Turma B` e os títulos `###` das equipes.
- Exibir ano, seed e a numeração das duas ordens no terminal.
- Informar erro claro para ano sem arquivo, estrutura sem equipes ou seed vazia.
- Não alterar `teams.md`, o calendário das bancas nem gravar o resultado do
  sorteio automaticamente.

## Abordagens

- **SHA-256 por equipe — aprovado.** Ordenar cada turma pelo hash de uma cadeia
  que contenha ano, seed, turma e nome da equipe. O resultado não depende da
  ordem do arquivo, do sistema operacional ou da implementação de embaralhamento
  do Python.
- **`random.Random` por turma — descartado.** Seria uma implementação simples,
  mas a garantia de reprodução ficaria acoplada ao comportamento do gerador e do
  `shuffle` da versão do Python.

## Implementação

Criar `courses/escola-de-ti/classes/sorteio.py` usando somente a biblioteca
padrão. O caminho de entrada será resolvido em relação ao próprio script, não ao
diretório de onde o usuário o chamar. Para cada equipe, o SHA-256 será calculado
sobre os campos ano, seed, turma e nome separados por um byte nulo; nome e hash
formarão a chave de ordenação determinística.

A CLI exigirá `ano` e `seed`. O ano será aceito como texto para localizar a pasta
correspondente, e a seed poderá ser qualquer texto não vazio. As duas turmas
serão obrigatórias e precisarão conter ao menos uma equipe; nomes duplicados em
uma mesma turma serão rejeitados.

## Documentação e verificação

Atualizar `classes/2026/README.md` com o comando, um exemplo e a origem dos
dados. Adicionar testes `unittest` para parsing, reprodutibilidade, independência
da ordem de entrada, separação por turma e erros de entrada. Executar duas vezes
o comando real de 2026 com a mesma seed, comparar integralmente as saídas e
conferir as 8 equipes da Turma A e 7 da Turma B. Testar também uma seed diferente
e um ano inexistente.

Publicar as alterações em um commit no talks público, sem incluir o ponteiro do
submódulo teacher já modificado e sem adicionar coautoria. O push permanece sob
controle do usuário.
