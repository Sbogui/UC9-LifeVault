PRAGMA foreign_keys = ON;

-- Kit sem itens.
INSERT INTO kit (id, nome) VALUES (3, 'Reserva');

-- JOIN (so o que tem par nos dois lados) NAO mostra o kit vazio.
-- LEFT JOIN traz todos os kits (tabela da esquerda) e, sem item, as colunas do item ficam vazias (None).
SELECT k.id, k.nome, i.id, i.nome, i.quantidade
FROM kit AS k LEFT JOIN item AS i ON i.kit_id = k.id
ORDER BY k.id, i.id;
