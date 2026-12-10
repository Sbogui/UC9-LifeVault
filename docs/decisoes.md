# Registro de decisões

| ID | Decisão | Motivo | Alternativa descartada | Consequência |
|---|---|---|---|---|
| D01 | Banco SQLite em arquivo local | App de um usuário, sem servidor, entregue como executável | MySQL/PostgreSQL ou nuvem | Zero instalação e dados só na máquina; sem sincronização nem backup automático |
| D02 | Documento anexado guarda só o caminho do arquivo | Nota fiscal traz CPF e valores; o app não precisa ler o conteúdo | Copiar o arquivo ou extrair texto para o banco | Menos dado pessoal tratado; o caminho quebra se o arquivo for movido |
| D03 | Sem OCR/IA, alertas externos, emergência e assinatura nesta UC | Cabem na UC: CRUD, camadas, ORM, importação CSV e executável | Reconhecimento automático de documentos | Entrada de dados manual; ideias registradas como futuras |
| D04 | Projeto fora do OneDrive | Sincronização pode conflitar com o arquivo SQLite | Pasta no Desktop com OneDrive | Caminho local simples, por exemplo `C:\dev\lifevault` |
| D05 | Banco MySQL para o exercício kits a partir da A08 | A atividade passa a utilizar MySQL 8.4 para praticar conexão com servidor, transações e persistência de dados | Continuar usando SQLite no exercício kits | O exercício kits utiliza MySQL; o aplicativo LifeVault mantém a decisão D01 de SQLite local |

## A confirmar com o cliente (do `requisitos.md`)
1. Compra em fim de mês (31/01 + 1 mês): dia 28/29 de fevereiro ou 1º de março? Impacto: cálculo de RF01 e RF03.
2. Tipos de arquivo aceitos no anexo e tamanho máximo. Impacto: validação de RF02.
3. Tempo aceitável da consulta de vencimentos e quantidade de bens (RQ01). Impacto: teste de desempenho.
4. O app pode guardar só o caminho do arquivo, sem ler o conteúdo, mesmo com CPF na nota? Impacto: D02.
