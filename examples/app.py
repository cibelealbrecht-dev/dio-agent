"""Exemplo didático local de login com SQLite (em memória).

Objetivo: comparar uma consulta SQL vulnerável a SQL Injection com a versão
corrigida usando consultas parametrizadas.

Aviso: este arquivo é exclusivamente educacional e roda localmente em memória,
sem exposição em rede e sem dependências externas (usa apenas a biblioteca
padrão do Python).
"""

import sqlite3


def criar_banco_demo() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com um usuário fictício para estudo."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        )
        """
    )
    # Nota didática: em sistemas reais, NUNCA armazene senhas em texto puro;
    # utilize hash seguro (ex.: Argon2, bcrypt ou scrypt) com salt.
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("aluna_dio", "SenhaDeExemplo!123"),
    )
    conexao.commit()
    return conexao


def login_vulneravel(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Versão VULNERÁVEL: concatena a entrada diretamente na consulta SQL.

    Problema: caracteres especiais na entrada podem alterar a estrutura da
    consulta (SQL Injection) e contornar a verificação de senha.
    """
    cursor = conexao.cursor()
    consulta = (
        f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    resultado = cursor.execute(consulta).fetchone()
    return resultado is not None


def login_seguro(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Versão CORRIGIDA contra SQL Injection: usa consulta parametrizada.

    Correção: os placeholders '?' separam o código SQL dos dados enviados pelo
    usuário, impedindo que a entrada altere a lógica da consulta.
    """
    cursor = conexao.cursor()
    consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = cursor.execute(consulta, (usuario, senha)).fetchone()
    return resultado is not None


def executar_demonstracao_local() -> None:
    """Compara o comportamento esperado das duas funções com entradas normais e anômalas."""
    conexao = criar_banco_demo()
    try:
        casos = [
            ("Credenciais válidas", "aluna_dio", "SenhaDeExemplo!123"),
            ("Senha incorreta", "aluna_dio", "senha_errada"),
            ("Entrada com aspas (teste sintático)", "aluna_dio' OR '1'='1", "qualquer"),
        ]

        for nome, usuario, senha in casos:
            vuln = login_vulneravel(conexao, usuario, senha)
            seguro = login_seguro(conexao, usuario, senha)
            print(f"{nome}: vulneravel={vuln} | seguro={seguro}")
    finally:
        conexao.close()


if __name__ == "__main__":
    executar_demonstracao_local()
