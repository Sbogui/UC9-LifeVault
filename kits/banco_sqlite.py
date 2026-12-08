"""Conexão com o banco dos kits."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path


def caminho_banco():
    # Calculado a partir deste arquivo, não da pasta do terminal: kits/banco.py -> raiz.
    return Path(__file__).resolve().parent.parent / "kits.db"


def abrir(caminho):
    caminho = Path(caminho)
    if not caminho.exists():
        # Recusa antes do connect, que criaria um banco vazio em silêncio.
        raise FileNotFoundError(f"banco não encontrado: {caminho}")
    con = sqlite3.connect(caminho)
    # Logo depois de abrir: o PRAGMA não vale se já houver transação aberta.
    con.execute("PRAGMA foreign_keys = ON")
    return con


@contextmanager
def conexao_banco(caminho=None):
    con = abrir(caminho if caminho is not None else caminho_banco())
    try:
        yield con
        con.commit()      # terminou bem: grava
    except Exception:
        con.rollback()    # deu erro: desfaz tudo o que o bloco fez
        raise             # e o erro segue para quem chamou
    finally:
        con.close()       # em qualquer caso, fecha
