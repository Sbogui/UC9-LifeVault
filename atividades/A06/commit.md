# Commit revisado (A06)

> Na raiz do repositório, no PowerShell. Cole as saídas reais. Só commit local: sem push e sem identidade global.

Comandos:
```
git status --short
git add -- docs/modelo-banco.md sql/esquema.sql sql/dados.sql sql/operacoes.sql sql/integridade.sql sql/bonus.sql README.md atividades/A06
git diff --cached --stat
git diff --cached
git config --local user.name
git config --local user.email
git commit -m "Cria banco dos kits com chave estrangeira e scripts SQL de dados, operacoes e integridade"
git log -1 --oneline
git status --short
```

git status --short (antes):

git diff --cached --stat:

O que conferi no diff (principalmente: o kits.db NÃO entrou):

Identidade (local):

Mensagem do commit:
Cria banco dos kits com chave estrangeira e scripts SQL de dados, operacoes e integridade

git log -1 --oneline:

git status --short (depois):
(esperado: vazio; o kits.db não aparece porque o .gitignore tem *.db)
