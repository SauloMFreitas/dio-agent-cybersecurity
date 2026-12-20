"""
Valida, em laboratório, que o SQL Injection existe na versão vulnerável
e foi mitigado na versão corrigida.

Uso (na raiz do projeto):  python lab/validar.py
"""

import contextlib
import importlib.util
import io
from pathlib import Path

PASTA = Path(__file__).parent
PAYLOAD = "' OR '1'='1' --"


def carregar(nome: str):
    spec = importlib.util.spec_from_file_location(nome, PASTA / nome / "app.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def testar(nome: str) -> dict[str, bool]:
    app = carregar(nome)
    conn = app.criar_banco()
    if hasattr(app, "criar_usuario"):
        # A versão corrigida não inclui credenciais fixas no código da aplicação.
        app.criar_usuario(conn, "ana", "ana123")
        app.criar_usuario(conn, "admin", "senha-admin-de-teste")
    with contextlib.redirect_stdout(io.StringIO()):  # esconde o print de debug
        return {
            "senha correta entra": app.login(conn, "ana", "ana123"),
            "senha errada é barrada": not app.login(conn, "ana", "errada"),
            "payload SQLi é barrado": not app.login(conn, "admin", PAYLOAD),
        }


if __name__ == "__main__":
    print(f"Payload de teste: {PAYLOAD!r}\n")
    for nome in ("vulneravel", "corrigido"):
        print(f"== {nome}/app.py")
        for caso, ok in testar(nome).items():
            print(f"  [{'OK ' if ok else 'FALHOU'}] {caso}")
        print()
