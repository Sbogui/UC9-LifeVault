# UC9-LifeVault

Aplicativo desktop (Python, Tkinter e SQLite) que organiza em um só lugar os **bens**, **documentos** e **vencimentos** de uma pessoa: o que ela tem, até quando está na garantia e onde está a nota fiscal.

Projeto da UC09 (Programar aplicativos computacionais com integração de banco de dados para desktop), Técnico em Desenvolvimento de Sistemas, Senac.

> **Estado atual:** fase de requisitos e planejamento. O código do aplicativo (`src/`) começa na A04. Todos os exemplos usam dados fictícios.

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
| [atividades/](atividades/) | Exercícios das aulas A01, A02 e A03 (código e respostas) |

## Estrutura
```
UC9-LifeVault/
  README.md      este arquivo
  docs/          documentação do projeto
  atividades/    exercícios das aulas (A01, A02, A03)
  src/           código do aplicativo (a partir da A04)
  tests/         testes automatizados (unittest)
  .gitignore     o que nunca entra no histórico
```

## Como executar e testar
Ainda não há aplicativo para executar. Quando existir código em `src/`:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m unittest -v
```
Requisitos: Python 3.10 ou superior (o módulo `sqlite3` já vem com o Python).

## Equipe
Aluno: Lucas Miranda Fernandez. Colega revisor: (preencher).
