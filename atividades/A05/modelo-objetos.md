# Modelo em objetos (A05)

## ItemKit
Atributos:
- `nome` (texto)
- `_quantidade` (inteiro; guardado por dentro, lido pela property `quantidade`)

Métodos:
- `__init__(nome, quantidade)`
- `quantidade` (property, só leitura)
- `retirar(quantidade)`: valida, subtrai e devolve o que sobrou
- `__repr__()`: mostra `ItemKit('Cabo', 3)`

Invariantes:
- O nome é sempre um texto que não é vazio.
- A quantidade é sempre um inteiro (`True` não vale) e nunca fica negativa. Na criação tem que ser maior que zero; depois de retirar tudo vale 0.
- Ninguém muda a quantidade de fora: só `retirar` muda, e ela valida antes de subtrair. Se a retirada for inválida ou maior que o disponível, a quantidade continua a mesma.

## Kit
Atributos:
- `nome`
- `_itens` (lista criada dentro do `__init__`, uma para cada kit)

Métodos:
- `itens` (property): devolve uma tupla, dá para ler e não dá para alterar
- `adicionar(nome, quantidade)`: cria um `ItemKit` válido, guarda e devolve o mesmo objeto
- `total()`: soma as quantidades atuais dos itens deste kit
- `__repr__()`: mostra `Kit('Redes', 2 itens)`

Invariantes:
- Dentro do kit só existem `ItemKit` válidos (um item inválido levanta erro antes de ser guardado).
- A lista de itens é de cada kit, nunca compartilhada com outro.
- `total()` é sempre a soma das quantidades atuais.

## Relação
Um Kit tem 0..N ItemKit (composição). O ItemKit não conhece o Kit. O Kit não herda de `list`, porque assim `clear`, `append` e `sort` ficariam abertos sem validação.

(No LifeVault seria parecido: o Bem valida na criação e tem 0..N documentos anexados.)

## Previsão
| Passo | Kit A (itens, total) | Kit B (itens, total) |
|---|---|---|
| A adiciona Cabo 3 | [ItemKit('Cabo', 3)], 3 | [], 0 |
| B adiciona Notebook 2 | [ItemKit('Cabo', 3)], 3 | [ItemKit('Notebook', 2)], 2 |
| Cabo de A retira 1 | [ItemKit('Cabo', 2)], 2 | [ItemKit('Notebook', 2)], 2 |

Conferir depois no depurador (painel Variáveis): o resultado tem que bater com esta tabela.
