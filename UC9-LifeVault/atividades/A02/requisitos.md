# Requisitos: LifeVault

> Todos os exemplos usam dados fictícios. Base: backlog da A01 (H1 registrar bem, H2 anexar documento, H3 ver vencimentos).

## Requisitos funcionais
| ID | Descrição | História |
|---|---|---|
| RF01 | Registrar um bem com nome, data de compra e prazo de garantia em meses | H1 |
| RF02 | Anexar a um bem um documento (nota fiscal etc.) a partir de um arquivo do computador e abri-lo pela ficha do bem | H2 |
| RF03 | Listar os bens cuja garantia vence nos próximos 30 dias, do mais próximo ao mais distante | H3 |

## Regras de negócio
| ID | Regra | Confirmada ou a confirmar (impacto) |
|---|---|---|
| RN01 | O prazo de garantia deve ser maior que zero meses; o fim da garantia é a data de compra mais o prazo | Prazo > 0: confirmada (critério da H1). Cálculo em fim de mês (compra em 31/01 + 1 mês): **a confirmar**; impacto: muda o resultado de RF01, RF03 e dos testes de fronteira |
| RN02 | O sistema só anexa documento se o arquivo existir; guarda apenas o caminho do arquivo, nunca o conteúdo no banco | Existência do arquivo: confirmada (critério da H2). Aceitar só PDF e imagem: **a confirmar**; impacto: define a validação de RF02 e a mensagem de recusa |

## Requisito de qualidade
| ID | O que medir | Condição | Limite | Estado |
|---|---|---|---|---|
| RQ01 | Tempo para listar os vencimentos (RF03) | 1.000 bens cadastrados, na máquina do aluno | até 2 s | **a confirmar** (limite e quantidade são propostas) |
| RQ02 | Dado pessoal no banco e nos registros de teste | Banco gerado pelos testes e dados de exemplo do repositório | nenhum e-mail, CPF ou telefone (verificado por `parece_dado_pessoal`) | confirmada (princípio da necessidade) |

## Critérios da RN principal (RN01)
| ID | Dado | Quando | Então | Tipo |
|---|---|---|---|---|
| CA01 | compra em 18/08/2026 | cadastro garantia de 12 meses | o fim da garantia é 18/08/2027 | válido |
| CA02 | o formulário de bens | informo garantia de 0 meses (ou negativa) | o cadastro é recusado com mensagem e nada é salvo | recusa |
| CA03 | compra em 18/08/2026 | cadastro garantia de exatamente 1 mês | o cadastro é aceito e o fim da garantia é 18/09/2026 | fronteira |

## Matriz de rastreabilidade
| Regra | História | Critério | Teste previsto |
|---|---|---|---|
| RN01 | H1 registrar bem | CA01 garantia de 12 meses vence em 18/08/2027 | test_garantia_12_meses_calcula_fim_da_garantia |
| RN01 | H1 registrar bem | CA02 garantia de 0 meses é recusada | test_garantia_zero_meses_e_recusada |
| RN01 | H1 registrar bem | CA03 garantia de 1 mês é aceita | test_garantia_de_um_mes_e_aceita |
| RN02 | H2 anexar documento | arquivo inexistente é recusado | test_anexo_de_arquivo_inexistente_e_recusado |
| RF03 | H3 ver vencimentos | só entra o que vence em até 30 dias | test_lista_apenas_vencimentos_em_30_dias |
| RQ02 | H1 e H2 (dados de teste) | CA-P04 e-mail e CPF são detectados | test_detecta_email_e_cpf |

## Perguntas ao cliente (viraram tarefas no backlog, não código)
1. Como tratar compra em fim de mês (31/01 + 1 mês)? Dia 28/29 de fevereiro ou 1º de março?
2. Quais tipos de arquivo podem ser anexados? Existe tamanho máximo?
3. Qual é o tempo aceitável para listar vencimentos e com quantos bens a pessoa trabalha?
4. A nota fiscal costuma trazer CPF: o sistema pode guardar só o caminho do arquivo, sem ler o conteúdo?
