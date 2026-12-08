"""Conexão com o MySQL dos kits: lê banco.ini, grava ou desfaz e fecha."""
import configparser
from contextlib import contextmanager
from pathlib import Path

import mysql.connector


def caminho_config():
    # Calculado a partir deste arquivo, não da pasta do terminal: kits/banco.py -> raiz.
    return Path(__file__).resolve().parent.parent / "banco.ini"


def ler_config(secao="mysql", caminho=None):
    caminho = Path(caminho) if caminho is not None else caminho_config()
    if not caminho.exists():
        raise FileNotFoundError(
            f"arquivo de configuração não encontrado: {caminho}. "
            "Copie banco.exemplo.ini para banco.ini, na raiz do projeto, e troque a senha."
        )
    leitor = configparser.ConfigParser()
    leitor.read(caminho, encoding="utf-8")
    if not leitor.has_section(secao):
        raise KeyError(f"seção [{secao}] não existe em {caminho}")
    dados = leitor[secao]  # a seção [DEFAULT] vale para todas as outras
    return {
        "host": dados["host"],
        "port": int(dados["port"]),
        "user": dados["user"],
        "password": dados["password"],
        "database": dados["database"],
    }


@contextmanager
def conexao_banco(config=None):
    con = mysql.connector.connect(**(config if config is not None else ler_config()))
    try:
        yield con
        con.commit()      # terminou bem: grava
    except Exception:
        con.rollback()    # deu erro: desfaz tudo o que o bloco fez
        raise             # e o erro segue para quem chamou
    finally:
        con.close()       # em qualquer caso, fecha
