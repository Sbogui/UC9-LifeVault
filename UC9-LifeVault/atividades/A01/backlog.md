# Backlog inicial: LifeVault (organização pessoal local)

> Dados fictícios em todos os exemplos.

## História 1 — Registrar um bem com garantia
Como pessoa que quer organizar suas coisas,
quero registrar um bem (ex.: notebook) com data de compra e prazo de garantia,
para saber até quando ele está coberto.

Critérios de aceite
- Dado o formulário de bens, quando cadastro "Notebook Teste" comprado em 18/08/2026 com garantia de 12 meses, então o bem aparece na lista com garantia até 18/08/2027.
- Dado o formulário de bens, quando informo nome vazio ou garantia de 0 meses ou negativa, então o cadastro é recusado com mensagem e nada é salvo. (recusa)

## História 2 — Anexar documento a um bem
Como pessoa que quer organizar suas coisas,
quero anexar a nota fiscal (arquivo PDF ou imagem) a um bem,
para achar o comprovante rapidamente quando precisar acionar a garantia.

Critérios de aceite
- Dado um bem existente, quando anexo o arquivo "nota_notebook.pdf", então o documento aparece na ficha do bem e posso abri-lo a partir dela.
- Dado um bem existente, quando o caminho do arquivo não existe, então o anexo é recusado com a mensagem "Arquivo não encontrado" e nada é salvo. (recusa)

## História 3 — Ver o que vence em breve
Como pessoa que quer organizar suas coisas,
quero ver o que vence nos próximos 30 dias (garantias, renovações),
para resolver a tempo o que é importante.

Critérios de aceite
- Dado um bem com garantia terminando daqui a 10 dias e outro terminando daqui a 200 dias, quando abro "Vencimentos dos próximos 30 dias", então vejo apenas o primeiro, ordenado do mais próximo para o mais distante.
- Dado que nada vence no período, quando abro a tela, então vejo a mensagem "Nada vence nos próximos 30 dias" em vez de uma lista em branco. (caso vazio)

## Definição de pronto da dupla
1. Código revisado pela outra pessoa da dupla (revisão registrada no cartão ou no commit).
2. Testes automatizados da história passam com `python -m unittest -v`, incluindo ao menos um caso de recusa ou fronteira.
3. Todos os critérios de aceite da história foram conferidos manualmente, com a evidência (saída do terminal ou captura) anexada ao cartão.
4. README atualizado e commit enviado ao GitHub, e o projeto roda em outra máquina da dupla seguindo só o README.

## Quadro
| A fazer | Fazendo | Revisão | Pronto |
|---|---|---|---|
| H2: Anexar documento a um bem | H1: Registrar um bem com garantia | | |
| H3: Ver o que vence em breve | | | |

## Fora do escopo desta UC (ideias futuras)
Leitura automática de documentos (OCR/IA), alertas por notificação, acesso de emergência por pessoa autorizada, sincronização na nuvem, planos pagos.
