"""Cadastra um lote de itens: tudo ou nada.
Corrigido: usa conexao_banco (caminho fixo, PRAGMA ligado antes do primeiro INSERT,
rollback no erro e conexão sempre fechada) e mostra a recusa na tela.
"""
import sqlite3

from kits.banco_sqlite import conexao_banco

LOTE = [
    "INSERT INTO item (kit_id, nome, quantidade) VALUES (99, 'Projetor', 1)",
    "INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)",
]


def main():
    try:
        with conexao_banco() as con:
            for comando in LOTE:
                con.execute(comando)
    except sqlite3.IntegrityError as erro:
        print("Lote recusado:", erro)
        return
    # Conexão nova: o with anterior já fechou a dele.
    with conexao_banco() as con:
        total = con.execute("SELECT count(*) FROM item").fetchone()[0]
    print("Lote gravado. Itens no banco:", total)


if __name__ == "__main__":
    main()
