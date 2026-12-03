"""Modelo do domínio de kits em objetos."""
from kits.regras import QuantidadeInvalida


class ItemKit:
    def __init__(self, nome, quantidade):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("o nome do item não pode ser vazio")
        # type(...) is int recusa o True, que o isinstance aceitaria
        if type(quantidade) is not int or quantidade <= 0:
            raise QuantidadeInvalida(f"quantidade inválida: {quantidade!r}")
        self.nome = nome
        self._quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        # todas as verificações vêm ANTES de mexer na quantidade
        if type(quantidade) is not int or quantidade <= 0:
            raise QuantidadeInvalida(f"retirada inválida: {quantidade!r}")
        if quantidade > self._quantidade:
            raise QuantidadeInvalida(
                f"retirada de {quantidade} acima do disponível ({self._quantidade})"
            )
        self._quantidade -= quantidade
        return self._quantidade

    def __repr__(self):
        return f"ItemKit({self.nome!r}, {self._quantidade})"


class Kit:
    def __init__(self, nome):
        self.nome = nome
        self._itens = []  # criada aqui, dentro do __init__: cada kit tem a sua lista

    @property
    def itens(self):
        return tuple(self._itens)  # tupla: dá para ler, não dá para alterar por fora

    def adicionar(self, nome, quantidade):
        item = ItemKit(nome, quantidade)  # se for inválido, levanta antes de guardar
        self._itens.append(item)
        return item

    def total(self):
        return sum(item.quantidade for item in self._itens)

    def __repr__(self):
        return f"Kit({self.nome!r}, {len(self._itens)} itens)"
