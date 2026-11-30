# A hipótese resiste a outro caso? (A03)

## Perguntas
1. **Valores-limite com disponível 3:** 0, 1, 3 e 4. São as bordas entre recusa, aceita e recusa.
2. **Primeiro passo quando o cliente relata saldo negativo:** reproduzir com a mesma entrada e anotar o que aconteceu (`processar_pedidos(3, [2, 5, -1])` deu -4).
3. **"Solicitada maior que 0 E menor ou igual ao disponível" em Python:** `solicitada > 0 and solicitada <= disponivel`.

## Situações (é problema ou não?)
- C02 começando com o saldo final do C01: **é problema**. Caso independente recomeça do disponível informado. Só os encadeados levam o saldo adiante.
- Escrever o teste que mostra o defeito e ver ele falhar antes de corrigir: **não é problema**. Prova que o teste pega o defeito.
- Trocar operadores até dar certo, sem hipótese: **é problema**. Pode esconder o defeito e não prova a causa.
- Testar os limites 0, 1, disponível e disponível + 1: **não é problema**. É o recomendado.
- Commit com `breakpoint()` dentro do laço: **é problema**. O programa trava para quem executar.
- Saldo 0 depois de retirar tudo: **não é problema**. Zero é válido; só o negativo é proibido.

## Achados (é problema real?)
Testes:
- Falta o limite de pedir exatamente o disponível: **problema real**.
- Falta o caso de pedido zero ou negativo: **problema real**.
- "Usar `print` no lugar de `assert`": **não é problema real**. O `assert` faz o teste falhar sozinho; o `print` depende de alguém olhar.

Relatório de defeito:
- Sem a entrada que reproduz e sem o resultado observado: **problema real**.
- Sem teste de regressão e só "funcionou": **problema real**.
- "Colocar o nome de quem fez o código com defeito": **não é problema real**. O relatório fala da causa e da correção, não de culpado.

## Pergunta de saída
Na volta do pedido 5: `pedido = 5`, `disponivel = 1`, `pedido > 0` é True e `pedido <= disponivel` é False. Com `or`, basta um ser True, então o 5 foi aceito. O teste que impede de voltar é `test_pedidos_2_5_e_menos_1_aceitam_so_o_2`.

(Confirme esses valores no depurador antes de entregar.)
