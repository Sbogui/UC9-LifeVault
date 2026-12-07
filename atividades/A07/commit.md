# Commit revisado (A07)

> Na raiz do repositório, no PowerShell. Cole as saídas reais. Só commit local: sem push e sem identidade global.

Antes de começar: o `kits.db` e o `README-A05-backup.md` não podem entrar. O `kits.db` é ignorado pelo `.gitignore`; o backup do README aparece como `??` e fica de fora porque o `git add` abaixo nomeia só os arquivos certos. (Se não precisar mais dele, apague.)

Comandos:
```
git status --short
git add -- kits/banco.py tests/test_banco.py verificar_ciclo.py cadastrar_lote.py README.md atividades/A07
git diff --cached --stat
git diff --cached
git config --local user.name
git config --local user.email
git commit -m "Cria modulo de conexao com transacao tudo ou nada e corrige cadastrar_lote"
git log -1 --oneline
git status --short
```

git status --short (antes):

git diff --cached --stat:

O que conferi no diff (principalmente: nenhum kits.db, nenhum kits\kits.db, sem .venv, sem README-A05-backup.md):

Identidade (local):

Mensagem do commit:
Cria modulo de conexao com transacao tudo ou nada e corrige cadastrar_lote

git log -1 --oneline:

git status --short (depois):
(esperado: só o README-A05-backup.md, se ainda existir)
