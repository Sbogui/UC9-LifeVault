# Quem decidiu isso? (A02)

## Perguntas
1. **"Sistema rápido", sem número. O que fazer?** Escrever um requisito com o que medir, em que condição e o limite, e marcar "a confirmar". Depois perguntar ao cliente. Quem decide o limite é ele, não a equipe.
2. **A planilha traz uma coluna de e-mail que nenhuma história usa.** Deixar a coluna de fora e perguntar ao cliente para que serve. Só se guarda o que é necessário para a finalidade. Criptografar não cria finalidade.
3. **Um arquivo real foi commitado e depois entrou no `.gitignore`.** Não resolve: o arquivo continua nos commits antigos. O `.gitignore` só vale para arquivos que ainda não entraram. Tem que limpar o histórico e avisar o professor.

## Situações (é problema ou não?)
- O único requisito é "o sistema será seguro": **é problema**. Ninguém consegue conferir.
- Regra escrita como "a confirmar", com o impacto e a pergunta ao cliente: **não é problema**. A suposição ficou visível e foi perguntada.
- O cliente mudou a RN01 e ninguém sabe quais testes mudar: **é problema**. A matriz de rastreabilidade serve para isso.
- Mudar o que o teste CA-P02 verifica para ele passar: **é problema**. O critério foi decidido antes. Se o teste falha, o código é que se corrige.
- Usar `operador1@exemplo.test` e `000.000.000-00` nos testes: **não é problema**. São dados falsos, não identificam ninguém.
- `*.db` no `.gitignore` antes do primeiro commit: **não é problema**. O banco é gerado e não é código.

## Achados (é problema real?)
Requisitos:
- RQ01 "deve ser rápido" sem medida: **problema real**.
- Falta o critério de fronteira da RN: **problema real**.
- "Os critérios devem estar em inglês": **não é problema real**. Dado/Quando/Então em português funciona. O que importa é a condição, a ação e o resultado que dá para ver.

`.gitignore` e `git status`:
- `.venv/` e `kits.db` aparecem como novos e não estão no `.gitignore`: **problema real**. Um `git add .` levaria os dois para o histórico.
- "A linha `.env` é desnecessária": **não é problema real**. Ela é barata e evita vazar segredo depois.
- "README.md não deveria entrar no repositório": **não é problema real**. O README diz como rodar e testar o projeto.

## Pergunta de saída
- Regra: RN01 (garantia maior que zero meses).
- História: H1, registrar bem.
- Critério: CA02, garantia de 0 meses é recusada e nada é salvo.
- Teste: `test_garantia_zero_meses_e_recusada`. Falharia se alguém trocasse `> 0` por `>= 0`.
