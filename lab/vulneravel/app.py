"""
LABORATÓRIO — CÓDIGO PROPOSITALMENTE VULNERÁVEL. NÃO USE EM PRODUÇÃO.

Login que monta o SQL concatenando o que a pessoa digitou.
Serve só para testar o DIO Agent com a skill `vulnerability-analysis`.
Roda 100% local, com um banco SQLite em memória.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'S3nh@Forte!')")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('ana', 'ana123')")
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # VULNERÁVEL: a entrada do usuário vira parte do comando SQL.
    consulta = (
        "SELECT id FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    print(f"[debug] SQL executado: {consulta}")
    return conn.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK!" if login(conn, usuario, senha) else "Usuário ou senha inválidos.")
