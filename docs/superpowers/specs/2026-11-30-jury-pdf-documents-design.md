---
title: "PDFs da banca — desenho aprovado"
created: 2026-11-30
updated: 2026-12-28
status: done
tags:
  - kind/docs
  - status/done
---
# PDFs da banca — desenho aprovado

## Entregas

- `evaluation/jury_scorecard.pdf`: versão imprimível A4 retrato da ficha pública, uma página por equipe.
- `evaluation/jury_scorecard.md`: mesma rubrica, com a conversão corrigida para respeitar os pesos 20/25/20/15/10/10.
- `teacher-escola-ti/data/2026/pre_jury_briefing.md` e `.pdf`: dossiê privado pré-banca, A4 paisagem, para professores e coordenação.
- `teacher-escola-ti/templates/pre_jury_briefing_template.md`: modelo genérico v1, sem dados de 2026, para reutilização ou revisão no próximo ano.

## Ficha pública

A fórmula aprovada é `Problema×4 + Solução×5 + Demo×4 + Pitch×3 + Processo×2 + Respostas×2`. Seis notas 5 resultam em 100. Os critérios, campos de preenchimento, feedback e orientações permanecem os mesmos.

## Dossiê privado

- Capa com “Pré-banca”, “Uso interno — professores e coordenação”, ano 2026 e versão do modelo v1.
- Orientações sobre A4/A5/A6 e ausência de cálculo final antes da banca.
- Quinze seções, uma por equipe, com propósito, referência da Avaliação 5 e Comentários da Pré Banca — pontos ainda não vistos ou não confirmados para a banca final.
- Tabelas com nome, RA, GitHub, A4, A5, Nota atual no cenário A6=0 — `(A4+A5)÷3`, uma casa decimal — e A6 em branco; aliases e situações especiais ficam sinalizados.
- 81 membros atuais e duas situações especiais devidamente sinalizadas.
- Nenhum conteúdo privado será copiado para o PDF público.

## Produção e verificação

Usar HTML temporário com CSS de impressão e Chrome headless, sem instalar dependências. Manter Markdown como fonte de longo prazo. Verificar integridade, número de páginas e texto com PDFKit; renderizar e inspecionar a ficha e amostras do dossiê. Remover os artefatos temporários após a verificação.

## Abordagens consideradas

1. **Escolhida:** fonte Markdown + PDF paginado, com template genérico privado. Combina impressão imediata e reutilização anual.
2. Apenas PDF: menor quantidade de arquivos, mas dificulta revisão e reutilização.
3. Dossiê compacto em tabela única: menos páginas, mas perde o contexto de cada equipe; foi substituído pela opção detalhada escolhida pelo usuário.
