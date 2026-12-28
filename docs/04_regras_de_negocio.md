# 4. Regras de negócio

## Entidades PF e PJ

- Cada lançamento pertence a uma entidade.
- Regras de classificação são específicas por entidade.
- Não misturar receitas e despesas pessoais com empresariais.

## Categorias

Os tipos de categoria conhecidos no serviço são:
- Receita
- Despesa Fixa
- Despesa Variável
- Investimento
- Outros

Categorias podem ter subcategorias. O usuário pode corrigir a classificação de uma movimentação.

## Aprendizado de classificação

A intenção funcional é que, ao corrigir uma categoria, o Klar possa oferecer a criação de uma regra para lançamentos futuros semelhantes.

- A regra pode usar descrição ou estabelecimento.
- A regra pertence à entidade PF ou PJ.
- Regras ativas devem ter precedência sobre a classificação sugerida pelo provedor.
- Regras devem ser editáveis, desativáveis e priorizadas.
- Antes de reclassificar lançamentos antigos em lote, o sistema deve informar quantos seriam afetados e solicitar confirmação.
- Correções manuais não devem ser sobrescritas silenciosamente por uma nova sincronização.

A tabela foi criada; o mecanismo de aplicação dessas regras ainda precisa ser implementado.

## Transações bancárias

- `POSTED` representa transação efetivada.
- `PENDING` representa transação pendente.
- Pendências não devem ser somadas como despesas efetivadas.
- Transferências entre contas próprias PF/PJ não devem ser tratadas automaticamente como receita ou despesa nova.
- Pagamento de fatura e compras no cartão precisam de tratamento que evite dupla contagem.
- Parcelas futuras devem ser tratadas como compromissos futuros, não como despesas efetivadas no período atual.

## Integridade e duplicidade

A estratégia proposta para identificar transações externas é utilizar provedor, conta de origem e identificador da transação. A tabela `transacoes_externas` e o processo de sincronização ainda não foram implementados.
