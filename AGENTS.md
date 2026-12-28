# AGENTS.md — endersonmenezes/talks

Orientações para assistentes de IA e contribuidores neste repositório público de palestras, eventos, cursos e workshops.

## Idioma e tom

- A prosa padrão de ensino, eventos e workshops é **português do Brasil (PT-BR)**.
- Frontmatter, tags e nomes de arquivo seguem o vocabulário em inglês já usado no cofre.

## Links e imagens

- Use **links Markdown relativos**, no formato de colchetes e parênteses, nunca wikilinks Obsidian.
- Referências internas de bloco devem ser âncoras HTML/Markdown que o GitHub renderiza, por exemplo `[1.1](#ref-1-1)` e `<span id="ref-1-1"></span>`.
- Imagens locais ficam em `assets/` e, a partir de `events/`, usam `../assets/...`.
- Links para o sistema de provas público apontam para o repositório `endersonmenezes/exam-escola-ti` no GitHub, não para caminhos internos de submódulo.

## Frontmatter

Todo Markdown público deve ter frontmatter YAML com, no mínimo:

- `title`, `created`, `updated`, `status`, `tags`

Valores de `status` em uso:

- `active` — conteúdo perene ou ainda em andamento, inclusive preparação 2027
- `done` — item encerrado
- `draft` — edição ou avaliação ainda preparada / pendente de revisão
- `template` — modelo reutilizável

Atualize `updated` quando o arquivo mudar de forma substantiva.

## Nomes

- Eventos: `YYYY-MM-DD_evento_cidade.md`
- Notas de curso: `note_*.md` em `snake_case`
- Pastas de curso em kebab-case: `escola-de-ti`, `devops-ai-eng-dados`
- Preserve o nome atual de cada palestra-base. O arquivo `presentations/talk-data-engineering-to-platform-engineering.md` permanece com hífen porque `enderson.dev` publica esse slug.

## Cursos universitários

Siga o padrão em [`courses/README.md`](courses/README.md):

- conteúdo perene na pasta do curso
- registros anuais em `classes/<ano>/`
- não copiar dados de um ano para o seguinte

## Submódulos pessoais

`courses/escola-de-ti/evaluation/exam-escola-ti` e `courses/escola-de-ti/evaluation/teacher-escola-ti` são **submódulos pessoais do Enderson**.

- Não altere `.gitmodules`.
- Não remova nem reescreva links para o submódulo privado `teacher-escola-ti`.
- Não modifique o conteúdo desses submódulos para acesso público ou anônimo.
- No GitHub web, arquivos do sistema de provas devem ser citados pela URL pública do repositório correspondente, quando o material for público.

## O que não fazer

- Não publicar nomes, RAs, notas ou avaliações individuais de alunos.
- Não tratar documentos em `docs/superpowers/` como changelog de cada execução.
- Não alterar licença, status ou nomes de arquivo fora do pedido em curso.
