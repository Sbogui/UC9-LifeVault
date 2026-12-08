"""Prova que uma falha no meio do bloco não deixa o lote pela metade."""
import sqlite3

from kits.banco_sqlite import conexao_banco


def contar_itens():
    # Conexão própria: só enxerga o que já recebeu commit.
    with conexao_banco() as con:
        return con.execute("SELECT count(*) FROM item").fetchone()[0]


def main():
    print("Itens antes:", contar_itens())
    try:
        with conexao_banco() as con:
            # Primeiro um item válido; depois o do kit 99, que não existe.
            con.execute("INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)")
            con.execute("INSERT INTO item (kit_id, nome, quantidade) VALUES (99, 'Projetor', 1)")
    except sqlite3.IntegrityError as erro:
        print("Recusado:", erro)
    print("Itens depois:", contar_itens())


if __name__ == "__main__":
    main()
