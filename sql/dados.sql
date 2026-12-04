PRAGMA foreign_keys = ON;

-- Dois kits ficticios (os kits entram antes dos itens).
INSERT INTO kit (id, nome) VALUES (1, 'Redes');
INSERT INTO kit (id, nome) VALUES (2, 'Suporte');

-- Tres itens: um Cabo em cada kit (mesmo nome, ids e kits diferentes).
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (1, 1, 'Cabo', 3);
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (2, 1, 'Switch', 1);
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (3, 2, 'Cabo', 5);

-- Conferencia: dois kits, tres itens e dois Cabos.
SELECT id, nome FROM kit;
SELECT id, kit_id, nome, quantidade FROM item;
SELECT id, kit_id FROM item WHERE nome = 'Cabo';
