# O objeto se defende? (A05)

## Perguntas
1. **O que é `self` em `kit_redes.adicionar("Cabo", 3)`?** O objeto que `kit_redes` referencia. É por ele que o método acha a lista daquele kit.
2. **Por que `Kit` guarda `ItemKit` em vez de herdar de `list`?** Um kit tem itens, não é uma lista. Herdando, `clear` e `append` ficam abertos sem validação.
3. **Para que serve a property `quantidade` sem setter?** Deixa ler, mas qualquer mudança tem que passar por `retirar`, que valida e preserva o estado.

## Situações (é problema ou não?)
- A lista de itens foi criada no corpo da classe e adicionar ao primeiro kit altera o segundo: **é problema**. Existe uma lista só para todos os kits.
- `retirar` faz todas as verificações antes de subtrair e, na recusa, a quantidade continua a mesma: **não é problema**. É o jeito certo.
- Uma tela altera `item._quantidade` direto para corrigir um valor errado: **é problema**. A regra de `retirar` deixa de ser consultada.
- `__repr__` mostra `ItemKit('Cabo', 3)` e a dupla usa isso no depurador: **não é problema**. Sem ele o depurador mostraria só um endereço.
- `__init__` termina com `return self` para criar o objeto: **é problema**. Quem cria o objeto é o Python, e o `__init__` não pode devolver nada (dá erro).
- `Kit.itens` devolve tupla e quem precisa acrescentar usa `kit.adicionar`: **não é problema**. A validação do item novo passa pelo `adicionar`.

## Achados (é problema real?)
Classe `Kit(list)` de outra dupla:
- Herdar de `list` expõe `clear`, `remove` e `sort`, que o domínio não autoriza: **problema real**.
- `append` aceita qualquer objeto, e o `total` quebra depois: **problema real**.
- "Uma classe que herda de `list` não pode ter o atributo `nome`": **não é problema real**. Pode ter, o problema é outro.

`ItemKit` de outra dupla:
- `retirar` altera antes de validar, e na recusa a quantidade já ficou negativa: **problema real**.
- `__init__` aceita nome vazio e quantidade zero, negativa ou texto: **problema real**.
- "O método deveria se chamar `get_retirar`": **não é problema real**. `retirar` é um bom nome, e `get_` é para ler, não para agir.

## Causa do defeito do kit legado (duas frases)
A lista `itens = []` estava no corpo da classe, então existia uma lista só, da classe, e todos os kits usavam ela. O `id(redes.itens)` e o `id(suporte.itens)` deram o mesmo número, ou seja, os dois kits apontavam para o mesmo objeto (conferir no depurador e colar os números aqui). A correção foi criar `self.itens = []` dentro do `__init__`, e depois disso os `id` ficaram diferentes e o Suporte mostrou 0.

## Pergunta de saída
- Onde mora o estado de cada kit: em `self._itens`, dentro de cada instância, criada no `__init__`.
- Único caminho para mudar a quantidade de um item: o método `ItemKit.retirar` (a property `quantidade` não tem setter).
- Teste que prova que dois kits não compartilham a lista: `test_dois_kits_nao_compartilham_itens`, e o de regressão `test_item_de_redes_nao_aparece_em_suporte`.
