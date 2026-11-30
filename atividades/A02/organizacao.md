# Organização do repositório

> Preencha as saídas dos comandos na SUA máquina. Não declare o repositório criado se o Git não estiver disponível.

## Raiz antes do git init
Saída de `git rev-parse --show-toplevel` (esperado: erro "not a git repository"; se mostrar uma raiz, pare e chame o professor):

(colar aqui)

## Estrutura criada
```
projeto-lifevault/
  README.md          como executar e testar
  docs/              requisitos, rastreabilidade, decisões
  src/               código do aplicativo (a partir da A04)
  tests/             testes automatizados
  .gitignore         o que nunca entra no histórico
```

## .gitignore
| Linha | Por que não entra no histórico |
|---|---|
| .venv/ | Ambiente virtual: é grande, específico de cada máquina e se recria com o `requirements.txt`; quem clonasse receberia binários que não funcionam em outro computador. |
| __pycache__/ | Cache gerado pelo Python: muda a cada execução e só polui o histórico com conflitos. |
| *.db | Banco SQLite gerado pelos testes e pelo uso: é dado, não código, e no LifeVault pode conter informações pessoais (bens, datas, caminhos de documentos). |
| .env | Segredos e configurações locais; se entrasse, ficaria para sempre no histórico, mesmo apagado depois. Vale deixar a linha desde já, antes de existir qualquer segredo. |
| dados-reais/ | Qualquer dado real (planilhas, exportações) nunca deve ficar na pasta do projeto; `.gitignore` não apaga o passado se entrar uma vez. |
| documentos-reais/ | Específico do LifeVault: notas fiscais e contratos de verdade trazem CPF, endereço e valores. Os exemplos do projeto devem ser fictícios. |

## Depois do git init
Saída de `git status --short`:

(colar aqui)

## Pendências (Git ausente, permissão, etc.)
(registrar aqui qualquer erro de `git --version` ou `git init`)

---
Comandos (PowerShell), sem commit, push ou configuração global:
```
git --version
mkdir projeto-lifevault; cd projeto-lifevault
git rev-parse --show-toplevel
mkdir docs, src, tests
New-Item README.md, .gitignore
git init
git status --short
```
Crie a pasta fora do OneDrive e fora de outro repositório (por exemplo `C:\dev\projeto-lifevault`).
