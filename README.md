# UC9-LifeVault

Aplicativo desktop (Python, Tkinter e SQLite) que organiza em um só lugar os **bens**, **documentos** e **vencimentos** de uma pessoa: o que ela tem, até quando está na garantia e onde está a nota fiscal.

Projeto da UC09 (Programar aplicativos computacionais com integração de banco de dados para desktop), Técnico em Desenvolvimento de Sistemas, Senac.

> **Estado atual:** planejamento concluído (requisitos, backlog, arquitetura). O pacote `kits` e o `app.py` são o exercício da A04 e A05 (regra de quantidade com exceção do domínio e modelo em objetos); o código do LifeVault vem nas próximas aulas. Todos os exemplos usam dados fictícios.

## Problema
As informações de uma pessoa ficam espalhadas em e-mails, PDFs, fotos e papéis. Quando algo quebra, ela não sabe se o bem ainda está na garantia nem onde está a nota.

## Escopo desta UC
| Entra | Fica fora (ideias futuras) |
|---|---|
| Registrar bens com data de compra e garantia (H1) | Leitura automática de documentos (OCR/IA) |
| Anexar documentos a um bem, guardando só o caminho do arquivo (H2) | Notificações e alertas fora do aplicativo |
| Listar o que vence nos próximos 30 dias (H3) | Acesso de emergência por pessoa autorizada |
| Banco SQLite local, sem servidor | Sincronização na nuvem e planos pagos |

## Documentação
| Arquivo | Conteúdo |
|---|---|
| [docs/requisitos.md](docs/requisitos.md) | RF, RN, RQ, critérios de aceite e matriz de rastreabilidade |
| [docs/backlog.md](docs/backlog.md) | Histórias, critérios Dado/Quando/Então, definição de pronto e quadro |
| [docs/arquitetura.md](docs/arquitetura.md) | Camadas (apresentação, domínio, dados) e decisão do SQLite local |
| [docs/decisoes.md](docs/decisoes.md) | Registro das decisões e do que ficou a confirmar |
| [docs/privacidade.md](docs/privacidade.md) | Dados tratados, princípio da necessidade e regras do repositório |
| [docs/revisao-colega.md](docs/revisao-colega.md) | Roteiro e registro da revisão feita pelo colega |
| [atividades/](atividades/) | Exercícios das aulas A01 a A05 (código e respostas) |

## Estrutura
```
UC9-LifeVault/
  .venv/             ambiente virtual (recriável, fora do Git)
  kits/
    __init__.py      marca o pacote
    regras.py        regra de quantidade e exceção QuantidadeInvalida
    modelo.py        classes ItemKit e Kit (objetos que protegem as regras)
  tests/
    __init__.py
    test_regras.py   testes de kits.regras e do app
    test_modelo.py   testes do modelo em objetos
  app.py             apresentação (usa kits.regras)
  kit_legado.py      versão antiga do kit, com a lista compartilhada corrigida
  requirements.txt   dependências (nenhuma externa)
  docs/              documentação do projeto
  atividades/        exercícios das aulas (A01 a A05)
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
Não é preciso ativar o ambiente: o comando já usa o Python de dentro da `.venv`. A pasta `.venv` nunca vai para o Git. Requisitos: Python 3.10 ou superior (a aula pede 3.12 ou mais novo); o `sqlite3` já vem com o Python.

## Equipe
Aluno: Lucas Miranda Fernandez. Colega revisor: (preencher).
