"""
app_fixed.py — Versão CORRIGIDA de app.py.

Correção aplicada: uso de consulta parametrizada (prepared statement), que
impede que a entrada do usuário seja interpretada como parte do comando SQL.

Isso mitiga o SQL Injection (CWE-89) relacionado à técnica MITRE ATT&CK
T1190 — Exploit Public-Facing Application.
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
    CORRIGIDO: a entrada do usuário é passada como parâmetro, nunca
    concatenada diretamente na string da consulta. O driver sqlite3 cuida do
    escaping corretamente, eliminando a possibilidade de injeção.
    """
    conexao = sqlite3.connect("banco_teste.db")
    cursor = conexao.cursor()
    query = "SELECT * FROM usuarios WHERE login = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()
    return resultado


if __name__ == "__main__":
    preparar_banco()

    print("--- Teste 1: login legítimo (deve funcionar) ---")
    print(login("admin", "senha123"))

    print("\n--- Teste 2: mesma tentativa de SQL Injection (deve falhar) ---")
    print(login("admin' --", "qualquercoisa"))
