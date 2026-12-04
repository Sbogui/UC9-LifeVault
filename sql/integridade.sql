PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Contagem antes: nenhum item no kit 99 (esse kit nao existe).
SELECT count(*) FROM item WHERE kit_id = 99;

-- Tentativa de item em kit inexistente: o banco tem que recusar.
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (10, 99, 'Orfao', 1);

-- Contagem depois: continua zero, a linha nao entrou.
SELECT count(*) FROM item WHERE kit_id = 99;
