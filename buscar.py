"""Busca itens de um kit pelo nome.
Uso: python buscar.py KIT TRECHO
"""
import sys

from kits.banco import conexao_banco
from kits.repositorio import buscar_itens


def main(argumentos):
    if len(argumentos) != 3:
        print("Uso: python buscar.py KIT TRECHO")
        return 1
    try:
        kit_id = int(argumentos[1])
    except ValueError:
        print("KIT precisa ser um número inteiro.")
        return 1
    with conexao_banco() as con:
        itens = buscar_itens(con, kit_id, argumentos[2])
    if not itens:
        print("Nenhum item encontrado")
    for linha in itens:
        print(linha)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
