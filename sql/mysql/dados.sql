-- Dados ficticios (os kits entram antes dos itens). Sem PRAGMA: o MySQL sempre confere a chave.
INSERT INTO kit (id, nome) VALUES (1, 'Treinamento Redes');
INSERT INTO kit (id, nome) VALUES (2, 'Suporte');

INSERT INTO item (id, kit_id, nome, quantidade) VALUES (1, 1, 'Cabo', 3);
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (2, 1, 'Notebook', 2);
INSERT INTO item (id, kit_id, nome, quantidade) VALUES (3, 2, 'Cabo', 5);
