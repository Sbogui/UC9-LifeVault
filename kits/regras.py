"""Regras do domínio de kits."""


class QuantidadeInvalida(ValueError):
    """Entrada que não representa uma quantidade inteira positiva."""


def ler_quantidade(texto):
    """Contrato: recebe str; devolve inteiro maior que zero ou levanta QuantidadeInvalida."""
    try:
        quantidade = int(texto)
    except ValueError as erro:
        raise QuantidadeInvalida(f"{texto!r} não é um número inteiro") from erro
    if quantidade <= 0:
        raise QuantidadeInvalida(f"{quantidade} não é maior que zero")
    return quantidade
