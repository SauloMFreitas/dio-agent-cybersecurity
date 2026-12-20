"""
Versão segura do exemplo de login.

Usa parâmetros SQL e armazena senhas como hashes PBKDF2 com sal.
O banco continua em memória e serve apenas para demonstração local.
"""

import getpass
import hashlib
import hmac
import secrets
import sqlite3

ITERACOES_PBKDF2 = 600_000


def _hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2-SHA256 com sal aleatório por senha."""
    sal = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_PBKDF2
    )
    return f"{sal.hex()}${digest.hex()}"


def _verificar_senha(senha: str, senha_hash: str) -> bool:
    """Compara a senha informada com o hash armazenado."""
    try:
        sal_hex, digest_esperado_hex = senha_hash.split("$", maxsplit=1)
        sal = bytes.fromhex(sal_hex)
        digest_esperado = bytes.fromhex(digest_esperado_hex)
    except (AttributeError, ValueError):
        return False

    digest_informado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_PBKDF2
    )
    return hmac.compare_digest(digest_esperado, digest_informado)


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL
        )
        """
    )
    return conn


def criar_usuario(conn: sqlite3.Connection, usuario: str, senha: str) -> None:
    if not usuario or not senha:
        raise ValueError("Usuário e senha não podem ficar vazios.")

    conn.execute(
        "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
        (usuario, _hash_senha(senha)),
    )
    conn.commit()


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    linha = conn.execute(
        "SELECT senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    return linha is not None and _verificar_senha(senha, linha[0])


if __name__ == "__main__":
    conn = criar_banco()
    try:
        print("Cadastro inicial para esta execução local.")
        novo_usuario = input("Novo usuário: ")
        nova_senha = getpass.getpass("Nova senha: ")
        criar_usuario(conn, novo_usuario, nova_senha)

        print("Faça login:")
        usuario = input("Usuário: ")
        senha = getpass.getpass("Senha: ")
        print("Login OK!" if login(conn, usuario, senha) else "Usuário ou senha inválidos.")
    finally:
        conn.close()
