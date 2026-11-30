# Rastreio da retirada

> A previsão abaixo foi feita pelo pseudocódigo, antes de executar. Ao rodar `python retirada.py`, compare linha a linha e anote a primeira divergência, se houver: ______

## Pseudocódigo
```
FUNÇÃO pode_retirar(disponivel, solicitada)
  SE solicitada > 0 E solicitada <= disponivel
    DEVOLVER verdadeiro
  DEVOLVER falso
FIM

FUNÇÃO saldo_apos_retirada(disponivel, solicitada)
  SE pode_retirar(disponivel, solicitada)
    DEVOLVER disponivel - solicitada
  DEVOLVER disponivel
FIM
```

## Casos independentes (cada um recomeça do disponível informado)
| Caso | Disponível | Solicitada | Condição | Permitida | Saldo |
|---|---|---|---|---|---|
| C01 | 3 | 2 | 2>0 V e 2<=3 V | True | 1 |
| C02 | 3 | 4 | 4>0 V e 4<=3 F | False | 3 |
| C03 | 3 | 3 | 3>0 V e 3<=3 V | True | 0 |
| C04 | 3 | 0 | 0>0 F (a segunda nem é avaliada) | False | 3 |
| C05 | 0 | 1 | 1>0 V e 1<=0 F | False | 0 |
| C06 | 3 | -1 | -1>0 F (a segunda nem é avaliada) | False | 3 |

## Pedidos encadeados (início: 3)
Aqui o disponível de cada linha é o saldo da linha anterior (nos independentes, sempre recomeça do valor informado).

| Pedido | Disponível antes | Aceito? | Disponível depois |
|---|---|---|---|
| 2 | 3 | Sim (2>0 e 2<=3) | 1 |
| 5 | 1 | Não (5>0, mas 5<=1 é falso) | 1 |
| -1 | 1 | Não (-1>0 é falso) | 1 |

Resultado esperado: aceitos [2], saldo final 1.
