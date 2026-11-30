"""A03: regra de retirada (RN: a saída não pode exceder o disponível).
Contrato: disponivel é inteiro não negativo; solicitada é inteiro.
"""


def pode_retirar(disponivel, solicitada):
    """True se a solicitada é positiva E cabe no disponível."""
    return solicitada > 0 and solicitada <= disponivel


def saldo_apos_retirada(disponivel, solicitada):
    """Devolve o saldo; na recusa, o saldo não muda."""
    if pode_retirar(disponivel, solicitada):
        return disponivel - solicitada
    return disponivel


if __name__ == "__main__":
    casos = [(3, 2), (3, 4), (3, 3), (3, 0), (0, 1), (3, -1)]
    for disponivel, solicitada in casos:
        permitida = pode_retirar(disponivel, solicitada)
        saldo = saldo_apos_retirada(disponivel, solicitada)
        print("Disponivel:", disponivel, "| Solicitada:", solicitada,
              "| Permitida:", "PENDENTE" if permitida is None else permitida,
              "| Saldo:", "PENDENTE" if saldo is None else saldo)
