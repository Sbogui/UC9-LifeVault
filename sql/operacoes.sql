PRAGMA foreign_keys = ON;

-- 1. Listagem filtrada e ordenada: itens com quantidade 2 ou mais, por nome.
SELECT id, nome, quantidade FROM item WHERE quantidade >= 2 ORDER BY nome, id;

-- 2. Cada item com o nome do seu kit (juncao).
SELECT k.nome AS kit, i.id, i.nome, i.quantidade
FROM item AS i JOIN kit AS k ON k.id = i.kit_id
ORDER BY k.id, i.id;

-- 3. Alterar apenas o Cabo do kit Suporte. O nome nao serve (existem dois Cabos): uso o id 3.
-- SELECT antes: tem que aparecer uma linha so.
SELECT id, kit_id, nome, quantidade FROM item WHERE id = 3;
UPDATE item SET quantidade = 4 WHERE id = 3;
-- SELECT depois: o id 3 mudou e o Cabo do kit Redes (id 1) continua com 3.
SELECT id, kit_id, nome, quantidade FROM item WHERE nome = 'Cabo' ORDER BY id;

-- 4. Remover um item (o Switch, id 2).
-- SELECT antes: uma linha so.
SELECT id, kit_id, nome, quantidade FROM item WHERE id = 2;
DELETE FROM item WHERE id = 2;
-- SELECT depois: o id 2 nao existe mais e sobraram 2 itens.
SELECT count(*) FROM item WHERE id = 2;
SELECT id, kit_id, nome, quantidade FROM item ORDER BY id;
