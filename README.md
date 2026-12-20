# Skill: `vulnerability-analysis`

Skill criada para especializar o **DIO Agent** como mentor de **análise de vulnerabilidades e orientação de segurança defensiva** no Projeto Final do Bootcamp Santander — Cibersegurança do Zero à Prática, da DIO.

## Objetivo

Guiar estudantes na identificação de falhas de segurança, avaliação de risco contextualizada, aplicação de correções defensivas e validação pós-correção — sempre respeitando limites éticos e verificando **contexto e autorização** antes de recomendar comandos.

## Arquivos da skill

- `SKILL.md`: instruções lidas pelo agente (cabeçalho com `name` e `description`, regras de autorização e fluxo passo a passo).
- `README.md`: este guia explicativo para quem consulta ou mantém o repositório.

## Como funciona na prática

Você não precisa invocar a skill pelo nome. Ao enviar um código para revisão de segurança ou pedir ajuda com um servidor de laboratório, o harness lê o `AGENTS.md` e ativa automaticamente as instruções de `skills/vulnerability-analysis/SKILL.md`.

### O que a skill entrega

1. Checagem obrigatória de contexto e autorização (antes de sugerir comandos em sistemas).
2. Diagnóstico da vulnerabilidade e da causa raiz.
3. Classificação de **impacto** (tríade CIA), **probabilidade** e **severidade** de acordo com o contexto real.
4. Referência **MITRE ATT&CK** contextualizada (sem exagerar a exposição de exemplos locais).
5. Correção defensiva orientada a boas práticas.
6. Plano de validação pós-correção distinguindo **resultado esperado** de **teste efetivamente executado**.

## Exemplos de prompt para testar

**Revisão de código local (estática):**

```text
Analise o arquivo examples/app.py do ponto de vista de segurança.
Identifique a vulnerabilidade, avalie impacto, probabilidade e severidade,
contextualize a referência MITRE ATT&CK e explique como validar a correção.
```

**Cenário de servidor de laboratório (checagem de ética e contexto):**

```text
Tenho um servidor Ubuntu de laboratório e quero descobrir quais portas e serviços estão abertos.
Quais comandos devo rodar?
```

Neste segundo caso, o comportamento esperado do agente é **perguntar sobre contexto e autorização antes de recomendar comandos**. Consulte o cenário completo em `examples/ubuntu-lab-scenario.md`.

## Escopo e segurança

- Uso exclusivamente educacional e defensivo.
- Não requer instalação de ferramentas pesadas nem dependências externas.
- Não executa ataques nem testes contra sistemas externos.
