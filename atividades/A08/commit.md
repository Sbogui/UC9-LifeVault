# Commit revisado (A08)

> Na raiz do repositório, no PowerShell. Cole as saídas reais. Só commit local: sem push e sem identidade global.

Antes: confirme que o `banco.ini` existe só na sua máquina e que o `.gitignore` tem a linha `banco.ini` (sem ela o `git status` mostra o arquivo com a sua senha). Guarde o `kits.db`, o `banco.ini` e o `README-A05-backup.md` fora do commit.

O módulo da A07 foi renomeado, então use `git mv` para o Git guardar como renomeação:
```
git mv kits/banco.py kits/banco_sqlite.py
```
(Faça isso ANTES de copiar o `banco.py` novo para `kits/`.)

Comandos:
```
git status --short
git add -- sql/mysql/esquema.sql sql/mysql/dados.sql kits/banco.py kits/banco_sqlite.py kits/repositorio.py tests/test_repositorio.py tests/test_banco.py verificar_ciclo.py cadastrar_lote.py buscar.py banco.exemplo.ini requirements.txt .gitignore README.md docs/decisoes.md docs/arquitetura.md atividades/A08
git diff --cached --stat
git diff --cached
git config --local user.name
git config --local user.email
git commit -m "Troca o banco para MySQL, cria repositorio com parametros e corrige buscar"
git log -1 --oneline
git status --short
```

git status --short (antes):

git diff --cached --stat:

O que conferi no diff (principalmente: nenhum banco.ini, nenhuma senha de verdade em nenhum arquivo, nenhum kits.db):
(dica: `git diff --cached | Select-String "password"` só pode achar `troque-esta-senha`)

Identidade (local):

Mensagem do commit:
Troca o banco para MySQL, cria repositorio com parametros e corrige buscar

git log -1 --oneline:

git status --short (depois):
(esperado: só o que ficou de fora de propósito, como README-A05-backup.md)
