# Fundamentos de cibersegurança defensiva

Referência rápida para o agente apoiar análises de vulnerabilidades e orientações de segurança de forma clara, ética e acessível.

## Conceitos essenciais

| Conceito | Definição simples | Exemplo prático |
|---|---|---|
| **Vulnerabilidade** | Uma fraqueza em um código, configuração, processo ou comportamento que pode ser explorada. | Consulta SQL montada concatenando texto digitado pelo usuário. |
| **Ameaça** | Qualquer agente, evento ou situação com potencial de explorar uma vulnerabilidade e causar dano. | Uma pessoa mal-intencionada tentando burlar a tela de login, ou um erro humano. |
| **Risco** | A combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria. | Risco alto quando uma falha de autenticação simples expõe dados sensíveis. |

> Em resumo: uma **ameaça** explora uma **vulnerabilidade** e gera um **risco**.

## Tríade CIA (ou CID)

Três pilares usados para avaliar o impacto de uma falha de segurança:

- **Confidencialidade (C):** garantir que apenas pessoas autorizadas acessem a informação (ex.: evitar vazamento de senhas ou dados pessoais).
- **Integridade (I):** garantir que dados e sistemas não sejam alterados de forma indevida (ex.: impedir modificação não autorizada de registros no banco).
- **Disponibilidade (A):** garantir que sistemas e dados continuem acessíveis para quem precisa deles (ex.: evitar quedas ou bloqueios de serviço).

## Classificação básica de risco

| Nível | Critério orientativo | Prioridade de ação |
|---|---|---|
| **Baixo** | Impacto reduzido ou exploração muito difícil no contexto atual. | Tratar no planejamento regular. |
| **Médio** | Impacto moderado ou exige pré-condições específicas. | Corrigir em curto/médio prazo. |
| **Alto** | Impacto relevante sobre confidencialidade, integridade ou disponibilidade, com exploração plausível. | Corrigir com prioridade. |
| **Crítico** | Comprometimento grave e provável (ex.: acesso administrativo indevido ou exposição ampla de dados). | Ação imediata e contenção. |

> A severidade **sempre depende do contexto**: a mesma falha tem risco diferente em um script local de estudo e em uma aplicação acessível pela internet.

## Referência MITRE ATT&CK (uso contextualizado)

O **MITRE ATT&CK** é uma base de conhecimento pública que cataloga táticas e técnicas usadas por atacantes no mundo real. Ao citar uma técnica:

- Explique **o que ela descreve** em linguagem simples.
- Indique **em que condições ela se aplica** ao cenário analisado.
- Não trate um ambiente local ou de laboratório como se estivesse exposto publicamente.

## Boas práticas defensivas fundamentais

- **Consultas parametrizadas:** nunca concatene entradas do usuário diretamente em comandos SQL ou de sistema.
- **Validação de entradas:** aceite apenas formato, tipo e tamanho esperados (preferencialmente com lista de permissão).
- **Princípio do menor privilégio:** conceda a usuários, contas e aplicações apenas as permissões estritamente necessárias.
- **Gestão segura de credenciais:** nunca salve senhas em texto puro nem credenciais fixas no código-fonte; use hash apropriado e variáveis de ambiente/cofres de segredos.
- **Atualizações e patches:** mantenha sistema operacional, bibliotecas e serviços atualizados.
- **Registros e monitoramento (logs):** registre tentativas de acesso e erros relevantes sem gravar senhas ou dados sensíveis.
- **Ambientes autorizados:** qualquer teste prático deve ocorrer apenas em código próprio, laboratórios controlados ou ambientes com autorização formal por escrito.
