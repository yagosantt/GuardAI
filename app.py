"""
app.py — Aplicação de teste INTENCIONALMENTE VULNERÁVEL a SQL Injection.

Finalidade: servir de entrada para o DIO Agent (com a skill
`vulnerability-analysis`) identificar a falha, explicar o risco e propor a
correção (ver app_fixed.py).

NÃO use este padrão de código em aplicações reais.
"""

import sqlite3


def preparar_banco():
    conexao = sqlite3.connect("banco_teste.db")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            login TEXT NOT NULL,
            senha TEXT NOT NULL
        )
    """)
    cursor.execute("DELETE FROM usuarios")
    cursor.execute(
        "INSERT INTO usuarios (login, senha) VALUES (?, ?)",
        ("admin", "senha123"),
    )
    conexao.commit()
    conexao.close()


def login(usuario, senha):
    """
    VULNERÁVEL: a consulta é montada concatenando diretamente a entrada do
    usuário, permitindo SQL Injection (ex.: usuario = "admin' --").
    """
    conexao = sqlite3.connect("banco_teste.db")
    cursor = conexao.cursor()
    query = (
        f"SELECT * FROM usuarios WHERE login='{usuario}' AND senha='{senha}'"
    )
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado


if __name__ == "__main__":
    preparar_banco()

    print("--- Teste 1: login legítimo ---")
    print(login("admin", "senha123"))

    print("\n--- Teste 2: exemplo de entrada maliciosa (SQL Injection) ---")
    print(login("admin' --", "qualquercoisa"))
