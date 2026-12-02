# Primeiro commit revisado (A04)

> Rode no PowerShell, na raiz do repositório. Cole as saídas reais. Só commit local: sem push nesta atividade e sem identidade global.

Comandos:
```
git status --short
git add -- kits/__init__.py kits/regras.py tests/__init__.py tests/test_regras.py app.py requirements.txt README.md atividades/A04
git diff --cached --stat
git diff --cached
git config --local user.name
git config --local user.email
git commit -m "Separa regra de quantidade em pacote kits com exceção do domínio"
git log -1 --oneline
git status --short
```

git status --short (antes):

Arquivos adicionados:
kits/__init__.py, kits/regras.py, tests/__init__.py, tests/test_regras.py, app.py, requirements.txt, README.md e os arquivos de atividades/A04.

git diff --cached --stat:

O que conferi no diff:
(ler linha por linha e escrever o que viu: sem .venv, sem __pycache__, sem .env, sem banco .db, sem dado real)

Identidade (local):
(colar o resultado de `git config --local user.name` e `user.email`)

Mensagem do commit:
Separa regra de quantidade em pacote kits com exceção do domínio

git log -1 --oneline:

git status --short (depois):
(esperado: vazio)
