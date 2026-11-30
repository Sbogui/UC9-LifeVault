# Investigue antes de concluir (A01)

## Previsão no papel (antes de codificar)
- Limite 1: Notebook (3) e Cabo (5) → ["Notebook", "Cabo"]
- Limite 4: só o Cabo (5) → ["Cabo"]
- Lista vazia, limite 1: nada para devolver → []

## Perguntas
1. **O que prova que a IDE usa o mesmo Python do terminal?** Comparar o caminho do `sys.executable` nos dois. Só a versão pode ser igual em instalações diferentes.
2. **O que é definição de pronto?** São critérios combinados antes, iguais para todas as histórias, que dá para conferir. "Acho que terminei" não prova nada.
3. **Onde fica a regra "quantidade tem que ser positiva"?** Na camada de domínio/serviço. Assim dá para testar sem abrir a janela, e a regra vale para qualquer tela.

## Situações (é problema ou não?)
- Cartão "Fazer o sistema" parado 3 semanas em Fazendo: **é problema**. É vago e não dá para conferir quando acabou.
- Entregar um incremento pequeno toda semana e reordenar o backlog depois de mostrar ao cliente: **não é problema**. É o jeito ágil de trabalhar.
- Mesma consulta SQL copiada em três eventos da tela: **é problema**. Se a tabela mudar, tem que corrigir em três lugares.
- Teste falha quando troco `>=` por `>`: **não é problema**. O teste está fazendo o trabalho dele.
- "Somos ágeis, então não registramos requisitos nem decisões": **é problema**. O Manifesto Ágil diz que documentação ainda tem valor.
- IDE e terminal com Pythons diferentes, registrado, e a IDE ajustada para o mesmo do terminal: **não é problema**. A diferença foi achada e resolvida.

## Achados de revisão (é problema real?)
Definição de pronto:
- "Funciona na minha máquina" não dá para conferir: **problema real**.
- Registrar horas por tarefa: **não é problema real**. É medida de tempo, não critério de pronto.
- "README não deveria estar na definição de pronto": **não é problema real**. O README que ensina a rodar o projeto faz parte de entregar.

Evento da tela:
- Validação, regra e acesso ao banco todos no mesmo evento: **problema real**. Mistura as três camadas.
- Aceita quantidade zero (`qtd < 0` em vez de `qtd <= 0`): **problema real**. No LifeVault é igual à regra da garantia de 0 meses, que deve ser recusada.
- "O `?` no SQL é inseguro, melhor usar f-string": **não é problema real**. O contrário é que é verdade: o `?` protege contra SQL injection e a f-string não.

## Pergunta de saída
Ao trocar `>=` por `>` falhou o teste `test_quantidade_igual_ao_limite_entra`. Ele pede o Notebook com quantidade 3 e limite 3, e com `>` o Notebook some da lista. Só esse teste olha a fronteira; os outros quatro continuaram passando com a função errada.
