# Análise de vulnerabilidade — `examples/app.py` (SQL Injection)

Documento de análise técnica defensiva referente ao exemplo didático [app.py](app.py).

## 1. Escopo e contexto do ativo

- **Artefato analisado:** `examples/app.py` (função `login_vulneravel` comparada com `login_seguro`).
- **Ambiente:** script Python local que usa SQLite **em memória** (`:memory:`), apenas com biblioteca padrão e dados fictícios.
- **Exposição:** **não está exposto publicamente** nem escuta portas de rede.
- **Observação adicional de código:** para manter o foco didático em SQL Injection, o exemplo armazena senha em texto puro no banco fictício; em aplicações reais, senhas devem ser armazenadas apenas como hash seguro (ex.: Argon2, bcrypt ou scrypt) com salt.

## 2. Identificação da vulnerabilidade e causa raiz

- **Vulnerabilidade:** SQL Injection (injeção de SQL) em `login_vulneravel`.
- **Causa raiz:** a consulta SQL é construída por interpolação direta de string (`f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"`). Como não há separação entre **código SQL** e **dados do usuário**, entradas contendo aspas e operadores lógicos alteram a lógica da consulta.

## 3. Avaliação de risco (impacto, probabilidade e severidade)

### Impacto (tríade CIA)

- **Confidencialidade — Alto (em cenário real):** permite bypass de autenticação e acesso a informações protegidas.
- **Integridade — Alto (em cenário real):** em consultas mais amplas ou com permissões elevadas no banco, injeção de SQL pode alterar ou apagar dados.
- **Disponibilidade — Médio (em cenário real):** consultas malformadas ou manipuladas podem causar erros inesperados e indisponibilidade.

### Probabilidade

- **No exemplo local atual (`examples/app.py`):** **Baixa**, pois é um script didático executado manualmente em memória, sem exposição de rede e sem dados reais.
- **Em uma aplicação real exposta (API/web):** **Alta**, pois a falha é simples de identificar e explorar sem privilégios prévios.

### Severidade

- **Contexto real (aplicação exposta a usuários/rede):** **Alta / Crítica** (pelo risco direto de bypass de autenticação e comprometimento de dados).
- **Contexto local de laboratório:** tratada como **estudo didático de alta criticidade conceitual**, justamente por ser uma falha clássica com correção simples.

## 4. Referência MITRE ATT&CK contextualizada

- **Técnica relacionada:** **T1190 — Exploit Public-Facing Application** (tática *Initial Access*).
- **O que descreve:** uso de falhas em aplicações acessíveis publicamente (como uma aplicação web ou API com SQL Injection) para obter acesso inicial a um ambiente.
- **Contextualização obrigatória:** o arquivo `examples/app.py` **não é uma aplicação exposta publicamente**; trata-se de um script local em memória. Portanto, `T1190` **não significa que este arquivo esteja exposto na internet**. Ela é citada aqui exclusivamente como **referência conceitual** para mostrar como esse mesmo padrão de vulnerabilidade se encaixaria na matriz ATT&CK caso estivesse publicado em produção.

## 5. Correção aplicada

Na função `login_seguro` de [app.py](app.py), a interpolação direta foi substituída por **consulta parametrizada** com placeholders (`?`):

```python
consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
resultado = cursor.execute(consulta, (usuario, senha)).fetchone()
```

Com isso, o driver SQLite trata `usuario` e `senha` estritamente como **valores literais**, nunca como instruções SQL.

### Boas práticas complementares para ambientes reais

- Armazenar senhas apenas com hash robusto e salt (nunca em texto puro).
- Aplicar princípio do menor privilégio na conta usada para conectar ao banco.
- Validar tamanho, tipo e formato das entradas no backend.
- Registrar falhas de autenticação sem gravar senhas em logs.
- Manter Python e dependências atualizados.

## 6. Validação pós-correção (esperado vs. executado)

> **Status real nesta entrega:** **não executado.** A validação automatizada em terminal não foi rodada nesta sessão porque o workspace ativo da ferramenta apontava para um diretório antigo inexistente. Nenhum teste está registrado como concluído.

### Comando para executar localmente

Na pasta raiz do projeto (`dio-agent-main/dio-agent-main/`), com Python 3 instalado:

```bash
python examples/app.py
```

### Resultados esperados (pendente de execução local)

| Caso de teste | `login_vulneravel` (esperado) | `login_seguro` (esperado) | Status |
|---|---|---|---|
| Credenciais válidas (`aluna_dio` / `SenhaDeExemplo!123`) | `True` | `True` | Não executado |
| Senha incorreta (`aluna_dio` / `senha_errada`) | `False` | `False` | Não executado |
| Entrada com aspas (`aluna_dio' OR '1'='1` / `qualquer`) | `True` (bypass ilustrativo) | `False` (entrada tratada como texto literal) | Não executado |

### Critério de aprovação quando o estudante executar

A correção é considerada validada localmente quando:
1. O caso de credenciais válidas continuar retornando `True` em `login_seguro`.
2. O caso de senha incorreta retornar `False` em ambas as funções.
3. O caso com aspas e operador lógico retornar `False` em `login_seguro` (comprovando o fim do bypass).
4. O resultado observado no terminal for registrado como **executado**, substituindo o status "Não executado" acima.
