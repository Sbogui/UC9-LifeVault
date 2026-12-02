# Recusa esperada ou defeito escondido? (A04)

## Perguntas
1. **Evidência de que o código roda dentro do ambiente virtual:** o Python da `.venv` imprimir `True` para `sys.prefix != sys.base_prefix`. Quem responde é o próprio processo que está rodando. A pasta existir não prova nada.
2. **Por que `QuantidadeInvalida` herda de `ValueError`?** Quem já trata `ValueError` continua funcionando, e quem quiser pode tratar só a falha de quantidade.
3. **Comando que mostra o que vai entrar no commit:** `git diff --cached`.

## Situações (é problema ou não?)
- Compactar a pasta `.venv` e mandar para o colega em vez do `requirements.txt`: **é problema**. A `.venv` guarda caminhos da minha máquina e não funciona em outra.
- `app.py` trata só `QuantidadeInvalida` e deixa o `NameError` aparecer: **não é problema**. O `NameError` é defeito do código e tem que aparecer para ser corrigido.
- Usar `except:` e devolver "Entrada recusada" para qualquer erro só para os testes passarem: **é problema**. Esconde o próximo erro de digitação do código.
- Criar `json.py` na raiz e o `import json` falhar em outro módulo: **é problema**. O Python acha o meu arquivo primeiro.
- `git diff --cached` mostra um `.env`; tiro do stage e ponho no `.gitignore`: **não é problema**. Ele não chegou a entrar em nenhum commit.
- Primeiro commit com a mensagem "ajustes": **é problema**. Daqui a um mês ninguém sabe o que mudou.

## Achados (é problema real?)
Função `ler_quantidade` de outra dupla (`try: return int(texto)` / `except: return 0`):
- O `except:` captura qualquer erro, até defeito do programa e Ctrl+C: **problema real**.
- Devolver 0 faz a recusa parecer um valor, e quem chama não distingue erro de resultado: **problema real**.
- "try/except é sempre pior que `texto.isdigit()`": **não é problema real**. O `isdigit()` recusa `-1` e ` +3 `, que o `int()` trata direito, e o try/except com exceção específica está certo.

`git diff --cached --stat` de outra dupla:
- Um arquivo da `.venv` está preparado: **problema real**.
- Os testes não aparecem, então o commit ficaria sem verificação: **problema real**.
- "O commit deveria esperar o projeto inteiro; commits pequenos atrapalham": **não é problema real**. Commits pequenos com mensagem clara ajudam a achar o que mudou.

## Pergunta de saída
O defeito escondido era o nome `quantidad` (sem o `e`) no `app.py`. Dava `NameError`, e o `except:` genérico transformava isso em "Entrada recusada", até para o "2". Troquei por `except QuantidadeInvalida as erro` e o traceback apareceu (`NameError: name 'quantidad' is not defined`).

Evidência no `git diff --cached` de que o commit não leva nada indevido: o `--stat` lista só os arquivos que eu nomeei (kits, tests, app.py, requirements.txt, README.md e atividades/A04), sem `.venv`, `__pycache__`, `.env` nem banco.
