# Minha estação (A01) — projeto LifeVault

| Verificação | Terminal | IDE |
|---|---|---|
| python --version | Python 3.10.11 | (preencher) |
| sys.executable | C:\Users\Usuario\AppData\Local\Programs\Python\Python310\python.exe | (preencher) |
| python -m sqlite3 -v | falhou: "No module named sqlite3.__main__; 'sqlite3' is a package and cannot be directly executed" | não se aplica |
| python -m tkinter abriu? | (preencher: sim/não, se a janela de teste abriu) | não se aplica |
| import sqlite3 funciona? | (preencher: saída de `python -c "import sqlite3; print(sqlite3.sqlite_version)"`) | não se aplica |

Comandos usados (PowerShell):

```
python --version
python -c "import sys; print(sys.executable)"
python -m sqlite3 -v
python -m tkinter
python -c "import sqlite3; print(sqlite3.sqlite_version)"
```

Na IDE, rode um arquivo com: `import sys; print(sys.executable)`

Mesmo Python nos dois meios? (compare o sys.executable, não só a versão): (preencher)

Pendências e mensagens de erro:
- `python -m sqlite3` só existe a partir do Python 3.12; no 3.10.11 a mensagem acima é esperada e não indica problema. A verificação equivalente é o `import sqlite3`, que vem embutido no Python (não se instala com pip).
- A pasta do projeto está dentro do OneDrive; arquivos SQLite podem dar conflito com a sincronização. Considerar manter o projeto fora do OneDrive.
