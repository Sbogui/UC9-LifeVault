# Organização do repositório

## Raiz do repositório
Saída de `git rev-parse --show-toplevel`:

C:/dev/UC9-LifeVault

A raiz é a pasta do projeto, fora do OneDrive.

## Estrutura criada
```
UC9-LifeVault/
  README.md          como executar e testar
  docs/              requisitos, rastreabilidade, decisões
  atividades/        exercícios das aulas (A01, A02, A03)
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

```
?? .gitignore
?? README.md
```

Só aparecem os dois arquivos porque o Git não lista pastas vazias (`docs`, `src` e `tests` ainda não tinham arquivos).

## Pendências (Git ausente, permissão, etc.)
Nenhuma: o Git estava disponível e o `git init` funcionou.