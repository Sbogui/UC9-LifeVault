# Privacidade e dados

## Dados tratados pelo aplicativo
| Dado | Finalidade | Observação |
|---|---|---|
| Nome do bem | Identificar o bem | Necessário |
| Data de compra e prazo de garantia | Calcular o fim da garantia e os vencimentos | Necessário |
| Caminho do arquivo anexado | Abrir a nota ou o contrato pela ficha do bem | Necessário; o conteúdo do arquivo não é lido nem copiado (D02) |

Não se coleta nome de pessoa, e-mail, CPF nem telefone. Notas fiscais costumam trazer CPF, por isso o app só guarda o caminho.

## Regras do repositório
- Dados e documentos de exemplo são fictícios (por exemplo "Notebook Teste", `operador1@exemplo.test`, `000.000.000-00`).
- `dados-reais/`, `documentos-reais/`, `*.db` e `.env` estão no `.gitignore`. O `.gitignore` não apaga o que já entrou no histórico.
- A verificação `parece_dado_pessoal` (A02) pode ser usada em testes para garantir que os dados de exemplo não tenham e-mail, CPF ou telefone (RQ02).
