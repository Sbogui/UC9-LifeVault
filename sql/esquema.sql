PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Tabela kit: um kit por linha (id e nome).
CREATE TABLE kit (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);

-- Tabela item: um item por linha. kit_id liga o item ao seu kit (chave estrangeira).
-- quantidade positiva: o CHECK faz o papel do QuantidadeInvalida da A05.
CREATE TABLE item (
  id INTEGER PRIMARY KEY,
  kit_id INTEGER NOT NULL REFERENCES kit(id),
  nome TEXT NOT NULL CHECK (length(trim(nome)) > 0),
  quantidade INTEGER NOT NULL CHECK (quantidade > 0)
);
