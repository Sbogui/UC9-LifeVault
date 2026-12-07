# O arquivo fantasma (bônus)

## Comando que rodei
Na raiz do projeto, no PowerShell:
```
cd kits
..\.venv\Scripts\python.exe -c "import sqlite3; sqlite3.connect('kits.db').execute('SELECT count(*) FROM item')"
Get-Item kits.db
cd ..
```

## Erro
```
sqlite3.OperationalError: no such table: item
```

## Arquivo que apareceu (pasta e tamanho)
`kits\kits.db`, com 0 bytes. O `kits.db` da raiz continuou intacto.

## Por que caminho_banco() não cria esse arquivo
O caminho `'kits.db'` é relativo, e o Python o procura na pasta em que o terminal está (`kits/`). Como lá não existe, o `connect` cria um banco vazio em silêncio, e o erro só aparece depois, no `SELECT`. O `caminho_banco()` calcula o caminho a partir do arquivo `kits/banco.py` (`Path(__file__)`), que é sempre o da raiz do projeto, qualquer que seja a pasta do terminal. E o `abrir()` ainda recusa com `FileNotFoundError` um caminho que não existe, antes do `connect`.

Depois: apaguei `kits\kits.db` (o da raiz fica).

