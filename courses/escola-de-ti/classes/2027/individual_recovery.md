---
title: "Recuperação Individual 2027 — Prova Prática e Entrevista"
type: evaluation
status: draft
area: career
project: escola-de-ti
tags:
  - kind/evaluation
  - area/career
  - project/escola-de-ti
  - status/draft
created: 2026-12-28
updated: 2026-12-28
---
# Recuperação Individual — Prova Prática e Entrevista

> ⚠️ **Pendente de revisão.** Este guia reproduz o formato de recuperação de
> 2026. A edição 2027 é anual em 2 semestres, e o sistema de avaliação está
> pendente de revisão para esse formato.

Guia preparado para a edição 2027. Tema, janela, track e links do enunciado
serão preenchidos somente se a recuperação deste ano for publicada depois da
revisão. O formato de 2026 permanece em
[recuperação individual de 2026](../2026/individual_recovery.md).

Avaliação individual para consolidação das competências da disciplina, composta
por uma **prova prática online de sete dias** e uma **entrevista presencial de
até 60 minutos**. O trabalho combina pesquisa, especificação, implementação,
testes, debugging, integrações e organização do processo no GitHub.

Este guia é público e pode ser compartilhado com o aluno. O enunciado operacional
completo ficará na track do sistema de provas; respostas de referência e o roteiro
detalhado do entrevistador permanecem no material privado do professor.

## 1. Composição da nota

| Etapa | Formato | Valor | Peso |
| --- | --- | ---: | ---: |
| Prova prática | Online, individual, 7 dias corridos | 0–100 | 50% |
| Entrevista | Presencial, individual, até 60 minutos | 0–100 | 50% |

```text
nota final = 0,5 × nota da prova prática + 0,5 × nota da entrevista
```

O resultado final é arredondado half-up para inteiro. As duas etapas são
necessárias: a entrevista não substitui a entrega, e uma entrega sem defesa
técnica não compõe sozinha a recuperação.

## 2. Prova prática online

- **Tema:** {{TEMA_DA_PROVA}}.
- **Janela:** 10.080 minutos, equivalentes a 7 × 24 horas.
- **Início:** commit do bot `chore: aplicar prova …`.
- **Entrega:** repositório Git com aplicação, testes, documentação, pesquisa e
  evidências do processo.
- **Stack:** livre, desde que seja possível executar localmente e em container
  seguindo o README.
- **Frontend:** {{FRONTEND}}.
- **Consulta:** permitida, com rastreabilidade obrigatória.
- **Track:** `exams/2027/{{TRACK}}/` no sistema de provas, publicada no dia da aplicação.

Os critérios, a pesquisa obrigatória e os mínimos de processo serão copiados
do enunciado oficial da track de 2027. Não reutilizar o tema nem os links da
edição 2026.

## 3. Como acessar e entregar

1. Acesse o repositório que o professor criou para você a partir do template
   `endersonmenezes/exam-escola-ti`.
2. Complete a identidade e o checklist da issue da prova.
3. Aplique a track indicada pelo professor para 2027.
4. Aguarde o commit de aplicação e o comentário com a variante.
5. Clone/puxe o repositório depois da aplicação e leia o enunciado inteiro.
6. Trabalhe com issues, branches e pull requests, integrando tudo à branch
   padrão antes do encerramento.
7. Atualize `README.md`, `FONTES.md` e as evidências no estado final.
8. Execute a auto-correção ao menos uma vez depois do último push.
9. Feche a issue da prova dentro da janela para gerar o registro do professor.

## 4. Entrevista presencial

- **Duração:** até 60 minutos.
- **Formato:** conversa técnica individual, navegação no repositório, execução
  de testes/fluxos e uma pequena atividade prática no próprio código.
- **Data e local:** combinados diretamente com o professor.
- **Material permitido:** o próprio repositório, ambiente de desenvolvimento e
  consulta pontual à documentação quando autorizada pelo professor.
- **Não permitido:** agente de IA editando arquivos, executando comandos ou
  operando o GitHub no lugar do aluno.

## 5. Consulta, IA e integridade

As regras comuns da disciplina continuam valendo: rastreabilidade das fontes,
IA apenas como consulta declarada, trabalho individual e proibição de alterar
caminhos protegidos do sistema de provas.

## 6. Checklist resumido

- [ ] Tema, track e links de 2027 preenchidos neste guia
- [ ] Enunciado publicado no sistema de provas
- [ ] Janela e entrevistas combinadas com os alunos elegíveis
