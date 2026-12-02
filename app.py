"""Apresentação: mostra o resultado; a regra fica em kits.regras."""
from kits.regras import QuantidadeInvalida, ler_quantidade


def descrever(texto):
    try:
        quantidade = ler_quantidade(texto)
    except QuantidadeInvalida as erro:
        return f"Entrada recusada: {erro}"
    return f"Quantidade pronta: {quantidade}"


if __name__ == "__main__":
    for texto in ["2", "0", "-1", "abc", "3.5"]:
        print(repr(texto), "=>", descrever(texto))
