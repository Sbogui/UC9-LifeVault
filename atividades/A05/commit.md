# Commit revisado (A05)

> Na raiz do repositório, no PowerShell. Cole as saídas reais. Só commit local: sem push e sem identidade global.

Comandos:
```
git status --short
git add -- kits/modelo.py tests/test_modelo.py kit_legado.py README.md atividades/A05
git diff --cached --stat
git diff --cached
git config --local user.name
git config --local user.email
git commit -m "Cria modelo Kit e ItemKit e corrige lista compartilhada no kit legado"
git log -1 --oneline
git status --short
```

git status --short (antes):

Arquivos adicionados:
kits/modelo.py, tests/test_modelo.py, kit_legado.py, README.md e os arquivos de atividades/A05.

git diff --cached --stat:

O que conferi no diff:
(escrever o que viu: sem .venv, __pycache__, .env, banco ou dado real)

Identidade (local):

Mensagem do commit:
Cria modelo Kit e ItemKit e corrige lista compartilhada no kit legado

git log -1 --oneline:

git status --short (depois):
(esperado: vazio)
