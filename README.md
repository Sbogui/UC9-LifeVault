# UC9-LifeVault

Aplicativo desktop (Python, Tkinter e SQLite) que organiza em um só lugar os **bens**, **documentos** e **vencimentos** de uma pessoa: o que ela tem, até quando está na garantia e onde está a nota fiscal.

Projeto da UC09 (Programar aplicativos computacionais com integração de banco de dados para desktop), Técnico em Desenvolvimento de Sistemas, Senac.

> **Estado atual:** planejamento do LifeVault concluído (requisitos, backlog e arquitetura). O aplicativo LifeVault ainda será implementado e manterá SQLite local. O pacote `kits` é um exercício separado, desenvolvido nas atividades A04 a A08: começou com SQLite e migrou para MySQL 8.4 na A08. Todos os exemplos usam dados fictícios.

## Problema
As informações de uma pessoa ficam espalhadas em e-mails, PDFs, fotos e papéis. Quando algo quebra, ela não sabe se o bem ainda está na garantia nem onde está a nota.

## Escopo desta UC
| Entra | Fica fora (ideias futuras) |
|---|---|
| Registrar bens com data de compra e garantia (H1) | Leitura automática de documentos (OCR/IA) |
| Anexar documentos a um bem, guardando só o caminho do arquivo (H2) | Notificações e alertas fora do aplicativo |
| Listar o que vence nos próximos 30 dias (H3) | Acesso de emergência por pessoa autorizada |
| Banco SQLite local para o aplicativo LifeVault | Sincronização na nuvem e planos pagos |

## Documentação
| Arquivo | Conteúdo |
|---|---|
| [docs/requisitos.md](docs/requisitos.md) | RF, RN, RQ, critérios de aceite e matriz de rastreabilidade |
| [docs/backlog.md](docs/backlog.md) | Histórias, critérios Dado/Quando/Então, definição de pronto e quadro |
| [docs/arquitetura.md](docs/arquitetura.md) | Camadas (apresentação, domínio, dados) e decisão do SQLite local |
| [docs/decisoes.md](docs/decisoes.md) | Registro das decisões e do que ficou a confirmar |
| [docs/privacidade.md](docs/privacidade.md) | Dados tratados, princípio da necessidade e regras do repositório |
| [docs/revisao-colega.md](docs/revisao-colega.md) | Roteiro e registro da revisão feita pelo colega |
| [atividades/](atividades/) | Exercícios das aulas A01 a A08 (código e respostas) |

## Estrutura
```
UC9-LifeVault/
  .venv/             ambiente virtual (recriável, fora do Git)
  kits/
    __init__.py      marca o pacote
    regras.py        regra de quantidade e exceção QuantidadeInvalida
    modelo.py        classes ItemKit e Kit (objetos que protegem as regras)
    banco.py         conexão com o kits.db: abrir, gravar ou desfazer, fechar
  tests/
    __init__.py
    test_regras.py   testes de kits.regras e do app
    test_modelo.py   testes do modelo em objetos
    test_banco.py    testes da conexão (usam banco temporário)
  app.py             apresentação (usa kits.regras)
  kit_legado.py      versão antiga do kit, com a lista compartilhada corrigida
  verificar_ciclo.py prova do tudo ou nada no kits.db
  cadastrar_lote.py  lote de itens, tudo ou nada (script herdado corrigido)
  requirements.txt   dependências (nenhuma externa)
  docs/              documentação do projeto (inclui modelo-banco.md)
  sql/               scripts do banco (esquema, dados, operações, integridade)
  kits.db            banco de prática, gerado pelos scripts (fora do Git)
  atividades/        exercícios das aulas (A01 a A07)
  src/               código do LifeVault (próximas aulas)
  README.md          este arquivo
  .gitignore         o que nunca entra no histórico
```

## Como executar e testar
Em uma pasta nova, no PowerShell, a partir da raiz do projeto (a primeira linha só vale para quem ainda vai clonar):
```
git clone https://github.com/Sbogui/UC9-LifeVault.git
cd UC9-LifeVault
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
.\.venv\Scripts\python.exe -m unittest -v
```
Não é preciso ativar o ambiente: o comando já usa o Python de dentro da `.venv`. A pasta `.venv` nunca vai para o Git. Requisitos: Python 3.12 ou superior (exigência da aula); o `sqlite3` já vem com o Python.

## Banco de dados (A06)

O banco de prática dos kits é o `kits.db`, gerado pelos scripts da pasta `sql/` (ele não entra no Git: o `.gitignore` tem `*.db`). Todos os dados são fictícios.

### Requisitos
- Python 3.12 ou mais novo no ambiente (o `python -m sqlite3` só existe a partir do 3.12). Conferir:
```
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m sqlite3 --version
```
- Nada para instalar: o `sqlite3` vem com o Python.

### Ordem de execução (na raiz do projeto, no PowerShell)
1. Recomeçar do zero (se já existir um `kits.db`):
```
if (Test-Path kits.db) { Remove-Item kits.db }
```
2. Criar as tabelas:
```
Get-Content sql\esquema.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
3. Cadastrar os dados:
```
Get-Content sql\dados.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
4. Consultar, alterar e remover:
```
Get-Content sql\operacoes.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
5. Testar a integridade:
```
Get-Content sql\integridade.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
6. (Opcional) Kit vazio com `LEFT JOIN`, depois do passo 4:
```
Get-Content sql\bonus.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
Cada comando abre uma conexão nova, por isso todo script começa com `PRAGMA foreign_keys = ON;`. Se aparecer `UNIQUE constraint failed: kit.id`, o `dados.sql` rodou duas vezes: apague o `kits.db` e recomece pela ordem acima.

### Resultados esperados
- `esquema.sql`: só mostra `(1,)` (o PRAGMA ligado) e nenhum erro.
- `dados.sql`: dois kits `(1, 'Redes')` e `(2, 'Suporte')`; três itens `(1, 1, 'Cabo', 3)`, `(2, 1, 'Switch', 1)` e `(3, 2, 'Cabo', 5)`; os dois Cabos `(1, 1)` e `(3, 2)`.
- `operacoes.sql`: a listagem filtrada mostra `(1, 'Cabo', 3)` e `(3, 'Cabo', 5)`; a junção mostra o kit de cada item; antes do UPDATE o id 3 aparece com 5 e depois com 4; antes do DELETE o id 2 aparece uma vez, depois a contagem é `(0,)` e sobram os itens 1 e 3.
- `integridade.sql`: `(1,)`, `(0,)`, a mensagem de erro e `(0,)`.
- `bonus.sql`: o kit vazio aparece uma vez, como `(3, 'Reserva', None, None, None)`.

### Evidências
- Linha alterada: item id 3 (Cabo do kit Suporte), quantidade de 5 para 4.
- Linha removida: item id 2 (Switch do kit Redes).
- Linha intacta: item id 1 (Cabo do kit Redes), continua com quantidade 3.
- Teste de integridade: `IntegrityError (SQLITE_CONSTRAINT_FOREIGNKEY): FOREIGN KEY constraint failed`; a contagem dos itens do kit 99 ficou em 0 antes e depois. Sem a linha do PRAGMA, em um banco recriado, o mesmo item entra e a contagem final vira `(1,)`.

## Conexão com o banco (A07)

### Onde fica o banco
O `kits.db` fica na **raiz do projeto** e não vai para o Git (o `.gitignore` tem `*.db`), então um clone novo não tem o banco. Para recriar, na raiz, no PowerShell:
```
if (Test-Path kits.db) { Remove-Item kits.db }
Get-Content sql\esquema.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
Get-Content sql\dados.sql -Raw | .\.venv\Scripts\python.exe -m sqlite3 kits.db
```
O módulo `kits/banco.py` calcula o caminho a partir do próprio arquivo, e não da pasta em que o terminal está. Se o banco não existir, ele recusa com `FileNotFoundError` em vez de criar um banco vazio em silêncio.

### O que conexao_banco garante
- Liga `PRAGMA foreign_keys = ON` logo depois de abrir, antes de qualquer INSERT, UPDATE ou DELETE (depois de uma transação aberta o PRAGMA não tem efeito).
- Tudo ou nada: se o bloco termina bem, grava (commit); se dá erro, desfaz tudo o que o bloco fez (rollback) e o erro segue para quem chamou.
- Fecha a conexão sempre, com ou sem erro.
- Usa o `kits.db` certo, mesmo rodando de outra pasta.

### Exemplo de uso
```python
from kits.banco import conexao_banco
with conexao_banco() as con:
    con.execute("INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)")
```

### Como conferir
```
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe verificar_ciclo.py
```
- Os testes devem terminar em `OK`. Os de `tests/test_banco.py` usam um banco temporário, então não mexem no `kits.db` do projeto.
- `verificar_ciclo.py` deve mostrar:
```
Itens antes: 3
Recusado: FOREIGN KEY constraint failed
Itens depois: 3
```
O número depende do estado do seu `kits.db` (3 em um banco recém-criado com os dois scripts); o que importa é o mesmo número antes e depois.
- `cadastrar_lote.py` mostra `Lote recusado: FOREIGN KEY constraint failed`, e nem o Projetor nem o Mouse entram.
- Se aparecer `database is locked`, há outro shell ou programa com o banco aberto e uma transação pendente: feche-o.

## Banco MySQL (A08)

O exercício `kits` utiliza MySQL 8.4 a partir da A08. Essa mudança pertence ao exercício de banco de dados e não altera a arquitetura do aplicativo LifeVault, que continua planejado para utilizar SQLite local.

### Requisitos

- MySQL Server 8.4 em execução na máquina.
- Cliente `mysql` disponível no terminal.
- Servidor configurado para aceitar conexões em `127.0.0.1`, porta `3310`.
- Conector oficial `mysql-connector-python`, registrado em `requirements.txt`.

Instalar as dependências do projeto:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Preparar o banco (uma vez por máquina)

Com o servidor MySQL em execução, acessar como `root`:

```powershell
mysql -h 127.0.0.1 -P 3310 -u root -p
```

Criar os bancos e o usuário da aplicação:

```sql
CREATE DATABASE kits;
CREATE DATABASE kits_teste;
CREATE USER 'kits_app'@'localhost' IDENTIFIED BY 'troque-esta-senha';
GRANT ALL PRIVILEGES ON kits.* TO 'kits_app'@'localhost';
GRANT ALL PRIVILEGES ON kits_teste.* TO 'kits_app'@'localhost';
exit
```

Use uma senha própria para o ambiente de treino. Não utilize senhas de contas pessoais.

### Configuração local

Copiar o arquivo de exemplo:

```powershell
Copy-Item banco.exemplo.ini banco.ini
```

Editar o `banco.ini` e informar a senha configurada para `kits_app`.

O arquivo `banco.ini` contém credenciais e permanece fora do Git, protegido pelo `.gitignore`. O arquivo `banco.exemplo.ini` pode ser versionado, pois contém apenas uma senha fictícia.

### Criar as tabelas e os dados

Na raiz do projeto, executar:

```powershell
mysql -h 127.0.0.1 -P 3310 -u kits_app -p kits
```

No cliente MySQL:

```sql
SOURCE sql/mysql/esquema.sql;
SOURCE sql/mysql/dados.sql;
SHOW CREATE TABLE item;
exit
```

O resultado de `SHOW CREATE TABLE` deve apresentar a chave estrangeira da tabela `item`.

### Como o código utiliza o banco

- `kits/banco.py`: lê as configurações do `banco.ini` e gerencia as conexões e transações.
- `kits/repositorio.py`: implementa as operações de persistência, utilizando consultas parametrizadas (`%s`).
- A seção `[mysql]` do arquivo de configuração identifica o banco principal.
- A seção `[teste]` identifica o banco utilizado pelos testes automatizados.

Exemplo de uso:

```python
from kits.banco import conexao_banco
from kits.repositorio import buscar_itens

with conexao_banco() as con:
    print(buscar_itens(con, 1, "Cabo"))
```

### Como testar

```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe buscar.py 1 "D'Avila"
.\.venv\Scripts\python.exe buscar.py 1 "' OR 1=1 -- "
.\.venv\Scripts\python.exe buscar.py 1 Cabo
```

Os testes devem terminar em `OK`. As buscas com apóstrofo e tentativa de SQL injection devem retornar `Nenhum item encontrado`, sem executar comandos indevidos.

A busca por `Cabo` deve retornar os itens correspondentes ao kit informado.


## Equipe
Aluno: Lucas Miranda Fernandez. Colega revisor: (preencher).
