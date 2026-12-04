# Modelo do banco dos kits

## Tabela kit
| coluna | tipo | regra |
|---|---|---|
| id | INTEGER | chave primária: identifica o kit sozinho |
| nome | TEXT | obrigatório (NOT NULL) |

## Tabela item
| coluna | tipo | regra |
|---|---|---|
| id | INTEGER | chave primária: identifica o item sozinho, mesmo com nome repetido |
| kit_id | INTEGER | chave estrangeira: REFERENCES kit(id); obrigatória (NOT NULL) |
| nome | TEXT | obrigatório e não vazio: CHECK (length(trim(nome)) > 0) |
| quantidade | INTEGER | obrigatória e positiva: CHECK (quantidade > 0) |

## Cardinalidade
Um kit tem 0 ou vários itens; cada item pertence a exatamente 1 kit (relação 1:N).

## O que aconteceu com a lista `self._itens`
Ela deixou de existir. No banco não há coluna que guarda uma lista, então a ligação mudou de lado: cada item guarda o `kit_id` do seu kit, e para ver os itens de um kit se faz uma consulta (junção).

## Como o banco ocupa o lugar do código da A05
| Na A05 (objetos) | No banco |
|---|---|
| `QuantidadeInvalida` para quantidade zero ou negativa | `CHECK (quantidade > 0)` recusa a linha |
| `ValueError` para nome vazio | `CHECK (length(trim(nome)) > 0)` |
| `kit.itens` guarda os `ItemKit` | `item.kit_id` aponta para `kit.id` |
| objeto referenciado (mesmo objeto) | chave primária `id` |

## Os dois Cabos
Dois itens podem se chamar Cabo. Para escolher um deles não se usa o nome: usa-se a coluna `id` (por exemplo `WHERE id = 3`).
