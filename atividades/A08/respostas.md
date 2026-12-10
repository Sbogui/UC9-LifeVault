# A busca está protegida? (A08)

## Hipóteses da abertura (antes de abrir o script)
1. **D'Avila:** o apóstrofo do nome fecha a string do SQL antes da hora, e o resto vira lixo para o MySQL (erro de sintaxe).
2. **' OR 1=1 --:** o texto digitado vira parte do comando: o `OR 1=1` deixa a condição sempre verdadeira e o `--` comenta o resto.

**Resultado:** as duas se confirmaram. Imprimindo o comando montado:
```
$ buscar_orig.py 1 "D'Avila"
COMANDO: SELECT id, nome, quantidade FROM item WHERE kit_id = 1 AND nome LIKE '%D'Avila%'
ProgrammingError: 1064 (42000): You have an error in your SQL syntax ... near 'Avila%'' at line 1

$ buscar_orig.py 1 "' OR 1=1 -- "
COMANDO: SELECT id, nome, quantidade FROM item WHERE kit_id = 1 AND nome LIKE '%' OR 1=1 -- %'
(1, 'Cabo', 3)
(2, 'Notebook', 2)
(3, 'Cabo', 5)
```
No primeiro, a string acaba em `%D` e o que sobra (`Avila%'`) não é SQL. No segundo, o MySQL entendeu `kit_id = 1 AND nome LIKE '%'` ou `1=1`, que é sempre verdade, e o `--` apagou o resto: vieram os itens de todos os kits, inclusive o do kit 2.

## Os três defeitos do buscar.py herdado
1. **Texto da busca e número do kit colados no SQL com f-string.** O apóstrofo quebra o comando e o SQL digitado vira comando (injeção). O número do kit nem tem aspas: o kit `"1 OR 1=1"` virou `WHERE kit_id = 1 OR 1=1 AND nome LIKE '%zzz%'` e trouxe os itens do kit 1, sem o filtro do nome.
2. **A senha está no código.** `password='troque-esta-senha'` e o usuário na linha do `connect`. Isso vai para o Git e fica no histórico mesmo se a linha for apagada. Correção: a configuração vem do `banco.ini` (fora do Git).
3. **A conexão não fecha se o `execute` der erro.** O `con.close()` é a última linha. No caso do D'Avila o script terminou com o erro antes de chegar nela (nada foi impresso depois do erro), e a conexão ficou aberta até o programa acabar. Correção: `conexao_banco()` fecha sempre, no `finally`.

## Saída dos testes e das buscas (buscar.py corrigido, banco kits recriado com os scripts de sql/mysql)
```
Ran 38 tests ... OK
$ buscar.py 1 "D'Avila"          -> Nenhum item encontrado
$ buscar.py 1 "' OR 1=1 -- "      -> Nenhum item encontrado
$ buscar.py 1 Cabo                -> (1, 'Cabo', 3)
$ buscar.py x Cabo                -> KIT precisa ser um número inteiro.
```
(Rodar na sua máquina e colar as suas saídas aqui. Aqui foi um MySQL 8.0; a aula usa o 8.4.)

Prova de que o teste pega o defeito: troquei o `execute` de `buscar_itens` por uma f-string, como no script herdado, e 3 testes falharam (o do apóstrofo, o da busca que atravessava e o do `100%`). Depois desfiz a troca.

## Perguntas
1. **Por que o item do kit 99 entrou com `kit_id INT NOT NULL REFERENCES kit(id)`?** O MySQL ignora o `REFERENCES` escrito na linha da coluna. A chave só existe com a cláusula `FOREIGN KEY`. O `SHOW CREATE TABLE item\G` mostra se existe uma linha `CONSTRAINT ... FOREIGN KEY`.
2. **Por que `"... WHERE nome = '%s'"` com `(nome,)` dá erro?** O conector já põe as aspas no valor; com aspas em volta do `%s` elas ficam duplicadas.
3. **O INSERT dentro de `with mysql.connector.connect(...) as con:` aparece em conexão nova?** Não. Esse `with` fecha a conexão sem commit, e o que estava pendente é descartado.

## Situações (é problema ou não?)
- `banco.ini` com a senha no `.gitignore` e `banco.exemplo.ini` com senha de mentira no repositório: **não é problema**. Quem clonar sabe o que preencher e não vê a senha.
- O aplicativo conecta como `root` para nunca ter erro de permissão: **é problema**. O `root` pode apagar qualquer banco do servidor; o `kits_app` só mexe em `kits` e `kits_teste`.
- A busca usa `LIKE %s` e passa `f'%{trecho}%'` como valor: **não é problema**. A f-string monta o valor, e não o comando; o valor vai por parâmetro.
- O usuário escolhe ordenar por nome ou quantidade, o código confere numa lista fixa e põe o nome da coluna com f-string, e o valor vai por `%s`: **não é problema**. Nome de coluna não pode ser parâmetro, e o texto vem da lista do código, não do usuário.
- `inserir_item` recebe um `ItemKit` que recusa quantidade zero, e o banco também tem `CHECK (quantidade > 0)`: **não é problema**. São duas camadas; o banco protege de quem escreve nele sem passar pelo `ItemKit`.
- Trocar `'` por `''` antes de montar a f-string: **é problema**. Esquece casos como a barra invertida e o número do kit sem aspas. Parâmetro é o único jeito certo de passar o valor.

## Achados da busca de outra dupla (é problema real?)
```python
cur.execute(sql, (kit_id, '%' + trecho + '%'))
```
- `'%' + trecho + '%'` concatena texto do usuário e abre brecha para injeção: **não é problema real**. Isso monta o valor, e o valor vai por parâmetro. A injeção só acontece quando o texto entra no comando.
- Sem `ORDER BY`, a ordem das linhas não é garantida e um teste que compara listas pode falhar de vez em quando: **problema real**.
- Um trecho com `%` ou `_` funciona como curinga: buscar `100%` traz também `1000`: **problema real**. O parâmetro protege o comando, mas dentro do `LIKE` o `%` ainda é curinga.

## Pergunta de saída
No herdado o texto digitado era colado dentro do comando: o apóstrofo fechava a string, o `OR 1=1` virava parte do SQL (sempre verdadeiro) e o `--` comentava o resto. Por isso vinham os itens do kit 2. No meu `buscar.py` o mesmo texto vai como parâmetro `%s`: o conector põe as aspas e os escapes, e o servidor recebe aquilo como um valor para comparar, não como comando. Ele procura um nome que contenha literalmente `' OR 1=1 -- `, não acha e mostra `Nenhum item encontrado`.

## Bônus: a busca por 100%
- **O que a busca trouxe e por quê:** buscar `100%` com o parâmetro simples traz `Fonte 100%` e `Fonte 1000`. O parâmetro protege o comando, mas dentro do `LIKE` o `%` do valor continua sendo curinga: `100%` vira "100 seguido de qualquer coisa", que casa com `1000`.
- **A mudança em `buscar_itens`:** o trecho passa por `_como_texto_comum`, que põe uma barra invertida antes de `\`, `%` e `_` (a barra primeiro, para não duplicar as novas). O `LIKE` do MySQL usa a barra invertida como escape por padrão.
- **O teste:** `test_busca_por_100_por_cento_traz_so_fonte_100` cadastra `Fonte 100%` e `Fonte 1000` no kit 1, busca `100%` e só vem a primeira; busca `Fonte_100` e não vem nada (o `_` não vale como "qualquer letra"). Os outros testes continuam passando.

## Ajuda recebida
Usei IA para montar os arquivos e conferi cada resultado rodando os testes e as buscas num MySQL. (Repetir na sua máquina antes de entregar.)

## Mudança no projeto

A decisão D01 continua válida para o aplicativo LifeVault, que mantém SQLite local. A partir da A08, o exercício `kits` passou a utilizar MySQL 8.4. O módulo da A07 foi preservado como `kits/banco_sqlite.py`, e os arquivos que dependiam dele tiveram seus imports ajustados.