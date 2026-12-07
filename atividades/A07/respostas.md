# A conexão se sustenta? (A07)

## Hipóteses da abertura (antes de ver o código)
1. O PRAGMA foi ligado tarde demais, depois de uma transação já estar aberta, e por isso não valeu.
2. O script abriu outro arquivo `kits.db` (pasta errada) e o item não passou pelo esquema do banco certo.

**Resultado:** a hipótese 1 se confirmou: `in_transaction` era `True` antes do PRAGMA e o PRAGMA continuou `(0,)` depois. A hipótese 2 foi descartada para o relato do suporte, porque o item do kit 99 apareceu no `kits.db` da raiz. Mas ela vira defeito 2 abaixo, porque o caminho relativo existe como problema separado.

## Saída de verificar_ciclo.py (banco recriado com os scripts da A06)
```
Itens antes: 3
Recusado: FOREIGN KEY constraint failed
Itens depois: 3
```
O item válido (Mouse) entrou primeiro no mesmo bloco, e mesmo assim a contagem voltou a 3: o rollback desfez também ele. 

## Os três defeitos do cadastrar_lote.py herdado
1. **O PRAGMA não protegeu.** O primeiro INSERT abre a transação sozinho, e o `PRAGMA foreign_keys = ON` vem depois, dentro dela, sem efeito. Evidência: `print(con.in_transaction)` antes do PRAGMA mostrou `True` e o PRAGMA continuou `(0,)`. O Projetor do kit 99 entrou: o script disse "Itens no banco: 5" e `PRAGMA foreign_key_check` mostrou `('item', 4, 'kit', 0)`.
2. **O banco é aberto da pasta em que o terminal está.** `sqlite3.connect('kits.db')` é relativo: rodando de dentro de `kits/`, o script deu `no such table: item` e deixou um `kits/kits.db` de 0 bytes. O banco de verdade ficou intacto, e o programa tinha aberto outro.
3. **A conexão continua aberta depois do `with`.** O `with` do sqlite3 só faz commit ou rollback e não fecha. Evidência: um `SELECT count(*)` depois do bloco funcionou e devolveu `(3,)`. A última linha do script só "funciona" por isso, e o arquivo fica preso até o programa acabar.

**Correção:** `cadastrar_lote.py` agora usa `conexao_banco`. Em um `kits.db` recriado ele mostra `Lote recusado: FOREIGN KEY constraint failed`, e uma contagem em conexão nova dá `(3,)`, sem Projetor e sem Mouse. Rodando de dentro de `kits/` o resultado é o mesmo.

## Perguntas
1. **Por que o item do kit 99 entrou mesmo com o PRAGMA ligado?** O INSERT abriu uma transação, e o PRAGMA não tem efeito com transação aberta.
2. **close() sem commit: a linha aparece em conexão nova?** Não. Fechar sem commit descarta o que estava pendente.
3. **Depois de `with sqlite3.connect(...) as con:` sem erro, como está a conexão?** Gravada e ainda aberta. O `with` do sqlite3 não fecha.

## Situações (é problema ou não?)
- `abrir()` liga o PRAGMA logo depois do `connect`, antes de devolver a conexão: **não é problema**. Ainda não há transação aberta; é o lugar certo.
- `verificar_ciclo.py` insere só o item do kit 99 e conclui, pela contagem igual, que o rollback funcionou: **é problema**. A contagem seria igual mesmo sem rollback. O item válido antes é que prova.
- O bloco captura `Exception`, faz rollback e não relança: **é problema**. Quem chamou acha que gravou, mas nada foi gravado.
- `caminho_banco()` usa `Path(__file__)` para achar o `kits.db` na raiz: **não é problema**. O resultado não muda com a pasta do terminal.
- O commit inclui o `kits.db` para a outra dupla não recriar: **é problema**. O `.gitignore` tem `*.db`, e o README da A06 já ensina a recriar.
- Os testes criam um banco temporário em vez de usar o `kits.db` do projeto: **não é problema**. Senão cada rodada de testes mexeria no banco do projeto.

## Achados do bloco da outra dupla (é problema real?)
```python
@contextmanager
def conexao_banco(caminho=None):
    con = abrir(caminho or caminho_banco())
    try:
        yield con
    finally:
        con.commit()
        con.close()
```
- O commit está no `finally`, então um lote que falha no meio grava as linhas que entraram antes do erro: **problema real**. Comprovei: com essa troca o teste "erro no meio do bloco desfaz o que veio antes" falha.
- Sem `except`, o erro do bloco é engolido: **não é problema real**. Sem `except`, o `finally` roda e o erro continua subindo para quem chamou. O problema desse bloco é outro, o commit no `finally`.
- `abrir()` está fora do `try`, então se o banco não existir a conexão fica aberta: **não é problema real**. Se o `abrir()` levanta o erro, nenhuma conexão foi criada, então não há o que fechar.

## Pergunta de saída
O PRAGMA estava ligado, mas depois do primeiro INSERT, que abriu a transação; com a transação aberta o PRAGMA não tem efeito, então o `REFERENCES` não foi conferido e o item do kit 99 entrou. No meu `conexao_banco`, o `abrir()` liga o PRAGMA logo depois do `connect`, antes de qualquer INSERT, e o lote roda dentro de um único bloco: se algo falha, o rollback desfaz tudo e o erro continua para quem chamou.

## Ajuda recebida
Usei IA para montar os arquivos e conferi cada resultado rodando os testes. A troca do bloco pelo caso da auditoria (commit no `finally`, sem `except`) fez 1 teste falhar, e depois desfiz a troca. 
