"""Testes do modelo em objetos. Rode da raiz: python -m unittest -v"""
import unittest

import kit_legado
from kits.modelo import ItemKit, Kit
from kits.regras import QuantidadeInvalida


class ItemKitTests(unittest.TestCase):
    def test_criacao_e_retirada(self):
        item = ItemKit("Notebook", 2)
        self.assertEqual(item.retirar(1), 1)
        self.assertEqual(item.quantidade, 1)

    def test_retirar_tudo_deixa_zero(self):
        item = ItemKit("Cabo", 3)
        self.assertEqual(item.retirar(3), 0)
        self.assertEqual(item.quantidade, 0)

    def test_nome_vazio_e_recusado(self):
        for nome in ("", "   "):
            with self.subTest(nome=nome):
                with self.assertRaises(ValueError):
                    ItemKit(nome, 1)

    def test_quantidade_invalida_na_criacao_e_recusada(self):
        for quantidade in (0, -1, True, "3", None):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(QuantidadeInvalida):
                    ItemKit("Cabo", quantidade)

    def test_retirada_invalida_nao_altera_a_quantidade(self):
        for retirada in (0, -1, 4):  # 4 é acima do disponível (3)
            with self.subTest(retirada=retirada):
                item = ItemKit("Cabo", 3)
                antes = item.quantidade
                with self.assertRaises(QuantidadeInvalida):
                    item.retirar(retirada)
                self.assertEqual(item.quantidade, antes)

    def test_quantidade_nao_pode_ser_atribuida_por_fora(self):
        item = ItemKit("Cabo", 3)
        with self.assertRaises(AttributeError):
            item.quantidade = 10

    def test_repr_mostra_o_estado(self):
        self.assertEqual(repr(ItemKit("Cabo", 3)), "ItemKit('Cabo', 3)")


class KitTests(unittest.TestCase):
    def test_adicionar_devolve_o_mesmo_objeto_guardado(self):
        kit = Kit("Redes")
        item = kit.adicionar("Cabo", 3)
        self.assertIs(kit.itens[0], item)

    def test_dois_kits_nao_compartilham_itens(self):
        a, b = Kit("A"), Kit("B")
        cabo = a.adicionar("Cabo", 3)
        self.assertEqual(len(a.itens), 1)
        self.assertEqual(len(b.itens), 0)
        b.adicionar("Notebook", 2)
        cabo.retirar(1)
        self.assertEqual(a.total(), 2)
        self.assertEqual(b.total(), 2)
        self.assertEqual(len(a.itens), 1)
        self.assertEqual(len(b.itens), 1)

    def test_itens_nao_permite_append_por_fora(self):
        kit = Kit("Redes")
        with self.assertRaises(AttributeError):
            kit.itens.append("qualquer coisa")

    def test_adicionar_item_invalido_nao_entra_no_kit(self):
        kit = Kit("Redes")
        with self.assertRaises(QuantidadeInvalida):
            kit.adicionar("Cabo", 0)
        self.assertEqual(kit.itens, ())

    def test_total_soma_as_quantidades_atuais(self):
        kit = Kit("Redes")
        kit.adicionar("Cabo", 3)
        kit.adicionar("Mouse", 2)
        self.assertEqual(kit.total(), 5)


class Regressao(unittest.TestCase):
    # Defeito do cliente: cabo cadastrado em Redes aparecia em Suporte.
    def test_item_de_redes_nao_aparece_em_suporte(self):
        redes = kit_legado.Kit("Redes")
        suporte = kit_legado.Kit("Suporte")
        redes.adicionar("Cabo", 3)
        self.assertEqual(redes.total(), 3)
        self.assertEqual(suporte.total(), 0)
        self.assertIsNot(redes.itens, suporte.itens)


if __name__ == "__main__":
    unittest.main()
