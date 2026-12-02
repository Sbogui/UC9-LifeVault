# Ambiente do projeto (A04)

| Verificação | Resultado |
|---|---|
| sys.executable no terminal | `C:\dev\UC9-LifeVault\.venv\Scripts\python.exe` |
| sys.executable na IDE | `C:\dev\UC9-LifeVault\.venv\Scripts\python.exe` |
| sys.prefix != sys.base_prefix | `True` |
| pip --version | `pip 24.2 (Python 3.12)` dentro da `.venv` |
| .venv/ no .gitignore? | Sim, linha `.venv/` |

requirements.txt:
```
# Sem dependências externas: o projeto usa só a biblioteca padrão do Python.
```

Pendências:
- Nenhuma pendência de configuração identificada.
- Comandos usados (PowerShell, na raiz do projeto):
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python --version
python -c "import sys; print(sys.executable)"
python -c "import sys; print(sys.prefix != sys.base_prefix)"
python -m pip --version
