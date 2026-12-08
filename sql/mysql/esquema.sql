-- Esquema dos kits no MySQL (traduzido do esquema da A06).
-- Apaga primeiro o item, que depende do kit, para poder rodar de novo.
DROP TABLE IF EXISTS item;
DROP TABLE IF EXISTS kit;

CREATE TABLE kit (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(80) NOT NULL
);

-- A chave estrangeira precisa da clausula FOREIGN KEY: o REFERENCES na linha da coluna o MySQL ignora.
CREATE TABLE item (
  id INT AUTO_INCREMENT PRIMARY KEY,
  kit_id INT NOT NULL,
  nome VARCHAR(80) NOT NULL,
  quantidade INT NOT NULL,
  CONSTRAINT chk_item_nome CHECK (CHAR_LENGTH(TRIM(nome)) > 0),
  CONSTRAINT chk_item_quantidade CHECK (quantidade > 0),
  FOREIGN KEY (kit_id) REFERENCES kit(id)
);
