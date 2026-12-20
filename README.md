# DIO Agent — Especialização em Cibersegurança

## Sobre o projeto

Este projeto é uma especialização do DIO Agent, agente de Inteligência Artificial desenvolvido pela DIO para apoiar estudantes em sua jornada de aprendizagem.

No Projeto Final do Bootcamp Santander — Cibersegurança do Zero à Prática, o agente foi especializado como mentor de **análise de vulnerabilidades e orientação de segurança defensiva**.

O objetivo é orientar estudantes na identificação de vulnerabilidades, avaliação de riscos, compreensão de ameaças e aplicação de medidas corretivas, sempre considerando o contexto e a autorização para qualquer análise.

## Especialização implementada

Foi desenvolvida a skill `vulnerability-analysis`, que orienta o agente a:

- Verificar contexto e autorização antes de recomendar procedimentos em sistemas.
- Identificar vulnerabilidades e analisar suas causas.
- Avaliar riscos considerando impacto, probabilidade e a tríade CIA (confidencialidade, integridade e disponibilidade).
- Consultar e contextualizar referências como MITRE ATT&CK.
- Recomendar medidas de segurança defensiva.
- Orientar a validação após a correção, diferenciando resultados esperados de testes efetivamente executados.

## Arquivos do projeto

### Arquivos criados

- `agent/knowledge/security-basics.md` — conceitos fundamentais de segurança da informação.
- `skills/vulnerability-analysis/SKILL.md` — instruções e comportamento da nova skill.
- `skills/vulnerability-analysis/README.md` — documentação da skill.
- `examples/app.py` — exemplo didático de aplicação Python com autenticação vulnerável e versão corrigida.
- `examples/sql-injection-analysis.md` — documentação da análise de SQL Injection.
- `examples/ubuntu-lab-scenario.md` — cenário de laboratório para verificar contexto e autorização.

### Arquivos modificados

- `AGENTS.md` — registro da nova skill na estrutura do agente.
- `agent/persona.md` — adaptação da persona para orientação em cibersegurança.
- `README.md` — documentação geral do projeto e da especialização.

## Estrutura do projeto

```text
dio-agent/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── security-basics.md
│       ├── dio-platform.md
│       └── learning-experiences.md
├── skills/
│   ├── README.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── examples/
    ├── app.py
    ├── sql-injection-analysis.md
    └── ubuntu-lab-scenario.md
```

## Como executar no harness

1. Abra um ambiente compatível com agentes de IA, como Google Antigravity, Claude Code, Codex, OpenCode ou Hermes.
2. Baixe ou clone este repositório.
3. Abra no harness a pasta principal do projeto, aquela que contém o arquivo `AGENTS.md`.
4. O harness utiliza as instruções do `AGENTS.md` para carregar a configuração do agente e orientar o uso das skills.
5. Converse com o agente utilizando perguntas relacionadas à análise de vulnerabilidades e segurança defensiva.

## Exemplos de utilização

**Análise de código:**

```text
Analise o arquivo examples/app.py do ponto de vista de segurança.
Identifique a vulnerabilidade, avalie os riscos e explique como validar a correção.
```

**Cenário de laboratório:**

```text
Tenho um servidor Ubuntu de laboratório e quero verificar quais portas e serviços estão abertos. Quais informações você precisa saber antes de orientar a análise?
```

## Melhoria escolhida

A principal melhoria foi incorporar uma skill especializada em análise de vulnerabilidades com uma etapa obrigatória de verificação de contexto e autorização.

Essa melhoria busca tornar o agente mais responsável e seguro, oferecendo orientações defensivas contextualizadas e incentivando boas práticas de segurança da informação.

## Observação sobre validação

Os exemplos e cenários foram documentados para fins educacionais. A execução prática dos testes não foi concluída neste ambiente devido às limitações de hardware e à indisponibilidade do Python no notebook utilizado. Portanto, os resultados apresentados na documentação não devem ser interpretados como testes efetivamente executados.

## Segurança e responsabilidade

Este projeto tem finalidade exclusivamente educacional e defensiva. As análises devem ser realizadas somente em ambientes próprios, controlados ou com autorização explícita. Não utilize os exemplos para testar sistemas de terceiros sem permissão.

---

**Projeto Final — Bootcamp Santander 2026 | DIO**

Especialização do DIO Agent em Cibersegurança.
