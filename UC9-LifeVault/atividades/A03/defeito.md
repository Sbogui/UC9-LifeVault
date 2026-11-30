# Relatório de defeito

**Entrada que reproduz:** `processar_pedidos(3, [2, 5, -1])` (rodar `python pedidos.py` com o arquivo original).

**Resultado esperado:** aceitos `[2]` e saldo final `1` (o 5 excede o que sobrou; o -1 não é positivo).

**Resultado observado:** aceitos `[2, 5]` e saldo final `-4`, igual ao relato do cliente.

**Hipótese:** a condição do `if` usa `or` onde a regra pede E: qualquer pedido positivo passa só por ser positivo, mesmo sem caber no disponível.

**Observação no depurador (pedido, disponivel, condição em cada volta):**

| Volta | pedido | disponivel | pedido > 0 | pedido <= disponivel | condição com `or` |
|---|---|---|---|---|---|
| 1 | 2 | 3 | True | True | True (aceito, disponivel vira 1) |
| 2 | 5 | 1 | True | **False** | **True** (aceito indevidamente, disponivel vira -4) |
| 3 | -1 | -4 | False | False | False (recusado, mas só porque o saldo já estava negativo) |

> Estes valores vêm do rastreio da regra; confira-os no depurador (F9 no `if`, F5, F10, painel Variáveis) e corrija qualquer diferença que você observar.

**Causa:** `if pedido > 0 or pedido <= disponivel`. Na volta do 5, `pedido > 0` já é verdadeiro e o `or` dispensa a segunda condição, então o pedido que excede o disponível é aceito e o saldo fica negativo. Trocar o `or` por `and` resolveria só esse caso; a correção escolhida reaproveita a regra única de `retirada.py`.

**Teste de regressão:** `Regressao.test_pedidos_2_5_e_menos_1_aceitam_so_o_2` (e `test_saldo_nunca_fica_negativo`).

**Correção:** em `pedidos.py`, o `if` passou a chamar `pode_retirar(disponivel, pedido)` e o saldo a vir de `saldo_apos_retirada(disponivel, pedido)`. Assim a regra fica em um só lugar e não há `breakpoint()` no código.

**Evidência de que passou:**
- Antes: com o `pedidos.py` original, `python pedidos.py` mostra `Aceitos: [2, 5]` e `Saldo final: -4`, e os 2 testes de `Regressao` falham (`[2, 5] != [2]` e `-4 not greater than or equal to 0`).
- Depois: `python pedidos.py` mostra `Aceitos: [2]` e `Saldo final: 1`, e `python -m unittest -v` roda 10 testes com OK.
- Teste dos limites: trocar `<=` por `<` em `pode_retirar` faz falhar `test_limite_igual_ao_disponivel_e_aceito`.
