# O banco recusa ou aceita? (A06)

## Perguntas
1. **Onde fica a ligação entre as tabelas?** Em `item`, na coluna `kit_id` que referencia `kit(id)`. Cada item tem um kit só; um kit com vários itens não cabe numa coluna.
2. **Por que o item com `kit_id` 99 foi aceito em outra execução?** O PRAGMA vale por conexão. Cada `python -m sqlite3` abre uma conexão nova, que começa com as chaves estrangeiras desligadas.
3. **Qual WHERE é o mais seguro para alterar só o Cabo do segundo kit?** `WHERE id = 3`, depois de conferir com um SELECT que é a linha certa. O nome se repete e a quantidade pode mudar.

## Situações (é problema ou não?)
- `DELETE FROM item;` sem WHERE: **é problema**. Apaga todas as linhas da tabela.
- SELECT com o mesmo WHERE antes do UPDATE, confirmando uma linha só: **não é problema**. É o certo.
- README manda rodar `operacoes.sql` antes do `esquema.sql`: **é problema**. Num banco novo a tabela `item` ainda não existe.
- `item` com `id` próprio além do `kit_id`, e dois itens de kits diferentes com o mesmo nome: **não é problema**. O `id` é que diferencia os dois Cabos.
- `quantidade` aceita zero porque o CHECK foi esquecido: **é problema**. Na A05 a regra era recusar, e agora quem recusa é o banco.
- Registrar a mensagem `FOREIGN KEY constraint failed` e um SELECT mostrando que a linha não entrou: **não é problema**. A mensagem sozinha não prova que nada foi gravado; o SELECT prova.

## Achados (é problema real?)
Esquema de outra dupla:
- `item.kit_id` sem `REFERENCES kit(id)`, então um kit inexistente seria aceito mesmo com o PRAGMA ligado: **problema real**.
- Tabelas no singular, deveriam estar no plural: **não é problema real**. É só convenção, e singular funciona.
- `id INTEGER PRIMARY KEY` sem `AUTOINCREMENT` gera ids repetidos: **não é problema real**. A chave primária nunca repete; o `AUTOINCREMENT` só impede reaproveitar um id apagado.

## Pergunta de saída
Para alterar só um dos Cabos eu uso o `id` do item (por exemplo `WHERE id = 3`). Para verificar: um SELECT antes com o mesmo WHERE, que tem que devolver uma linha só, o UPDATE, e um SELECT depois mostrando o id 3 com a quantidade nova e o Cabo do kit Redes (id 1) ainda com 3.

## Observações para registrar
- O `python -m sqlite3` precisa do Python 3.12 ou mais novo (a aula avisa para chamar o professor se der erro de módulo).
- Ajuda de IA: usei para montar os scripts e conferi cada resultado rodando os scripts na ordem. (Conferir também na sua máquina antes de entregar.)
