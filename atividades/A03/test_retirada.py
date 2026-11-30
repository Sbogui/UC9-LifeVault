"""A03: testes por partição e valor-limite, e o teste de regressão do defeito."""
import unittest

from pedidos import processar_pedidos
from retirada import pode_retirar, saldo_apos_retirada


class PodeRetirar(unittest.TestCase):
    # Partição: de 1 até o disponível (aceita).
    def test_pedido_dentro_da_faixa_e_aceito(self):
        self.assertIs(pode_retirar(3, 2), True)
        self.assertEqual(saldo_apos_retirada(3, 2), 1)

    # Partição: zero ou negativo (recusa, saldo continua 3).
    def test_pedido_negativo_e_recusado(self):
        self.assertIs(pode_retirar(3, -1), False)
        self.assertEqual(saldo_apos_retirada(3, -1), 3)

    # Partição: acima do disponível (recusa, saldo continua 3).
    def test_pedido_acima_do_disponivel_e_recusado(self):
        self.assertIs(pode_retirar(3, 5), False)
        self.assertEqual(saldo_apos_retirada(3, 5), 3)

    # Limite 0: pedido zero é recusado.
    def test_limite_zero_e_recusado(self):
        self.assertIs(pode_retirar(3, 0), False)
        self.assertEqual(saldo_apos_retirada(3, 0), 3)

    # Limite 1: o menor pedido válido é aceito.
    def test_limite_um_e_aceito(self):
        self.assertIs(pode_retirar(3, 1), True)
        self.assertEqual(saldo_apos_retirada(3, 1), 2)

    # Limite disponível: pedir exatamente o disponível é aceito e o saldo 0 é válido.
    def test_limite_igual_ao_disponivel_e_aceito(self):
        self.assertIs(pode_retirar(3, 3), True)
        self.assertEqual(saldo_apos_retirada(3, 3), 0)

    # Limite disponível + 1: é recusado.
    def test_limite_disponivel_mais_um_e_recusado(self):
        self.assertIs(pode_retirar(3, 4), False)
        self.assertEqual(saldo_apos_retirada(3, 4), 3)

    # Estoque zerado: qualquer pedido positivo é recusado.
    def test_estoque_zerado_recusa_pedido_positivo(self):
        self.assertIs(pode_retirar(0, 1), False)
        self.assertEqual(saldo_apos_retirada(0, 1), 0)


class Regressao(unittest.TestCase):
    # Defeito do cliente: com 3 disponíveis, os pedidos [2, 5, -1] deixavam saldo -4.
    # Esperado: aceita só o 2 e termina com saldo 1 (5 excede o que sobrou; -1 não é positivo).
    def test_pedidos_2_5_e_menos_1_aceitam_so_o_2(self):
        saldo, aceitos = processar_pedidos(3, [2, 5, -1])
        self.assertEqual(aceitos, [2])
        self.assertEqual(saldo, 1)

    def test_saldo_nunca_fica_negativo(self):
        saldo, _ = processar_pedidos(3, [2, 5, -1])
        self.assertGreaterEqual(saldo, 0)


if __name__ == "__main__":
    unittest.main()
