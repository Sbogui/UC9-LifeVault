# Camadas do aplicativo LifeVault

| Responsabilidade | Camada | Por quê |
|---|---|---|
| Mostrar mensagem de erro ao usuário | Apresentação | É a tela que fala com o usuário; se a interface mudar, esse código muda. |
| Recusar garantia menor ou igual a zero meses | Domínio / serviço | É regra de negócio: precisa ser testável sem abrir janela e valer para todas as telas. |
| Executar INSERT na tabela bem | Dados | É SQL; se o banco ou as tabelas mudarem, só esse código muda. |
| Ler o texto digitado no campo data de compra | Apresentação | Depende do widget da tela; a conversão do texto fica na tela e a validação no serviço. |
| Calcular a data de fim da garantia (compra + meses) | Domínio / serviço | É regra de cálculo, independente de tela e de banco. |
| Abrir e fechar a conexão com o banco | Dados | Detalhe de acesso ao banco, que nenhuma tela ou regra deve conhecer. |

## Decisão de arquitetura
**Contexto:** o LifeVault guarda informações pessoais sensíveis (bens, notas fiscais, vencimentos) de uma pessoa, em um único computador, e precisa ser entregue como executável que roda em outra máquina sem instalar servidor.

**Decisão:** usar SQLite em arquivo local (módulo `sqlite3` já incluído no Python), com os documentos anexados guardados como caminhos de arquivo.

**Alternativa descartada:** banco em servidor (MySQL/PostgreSQL) ou nuvem, por exigir instalação, configuração, usuário e senha para um sistema de um único usuário, e por levar dados pessoais para fora da máquina da pessoa.

**Consequência (inclua uma negativa):**
- Positiva: zero instalação; os dados ficam só no computador do usuário (bom para privacidade); o banco é um arquivo que acompanha o executável e facilita testes e distribuição.
- Negativa: sem sincronização entre aparelhos e sem backup automático; se o arquivo ou o computador se perder, os dados se perdem, e os caminhos dos anexos quebram se o arquivo for movido. Recursos como acesso de emergência por outra pessoa exigiriam migrar para banco em servidor ou nuvem; manter o SQL isolado na camada de dados reduz esse custo.

## Atualização (A08)

A arquitetura descrita acima continua válida para o aplicativo LifeVault, que mantém SQLite local. Na A08, a mudança para MySQL 8.4 ocorreu no exercício `kits`, utilizado para praticar conexão com servidor, transações e consultas parametrizadas. A separação entre conexão e repositório ajudou a organizar essa mudança sem alterar a decisão de banco de dados do LifeVault.