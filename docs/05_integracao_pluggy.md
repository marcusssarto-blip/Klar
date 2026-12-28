# 5. Integração Pluggy / Open Finance

## Situação

A autenticação e consultas de contas e transações foram testadas com sucesso em ambiente de desenvolvimento. Os dados usados nos testes foram identificados como fictícios pelo responsável pelo projeto. A integração ainda não está ligada ao fluxo de persistência do Klar.

## Dados observados na API

Entre os campos retornados nos testes estavam:
- identificador da transação;
- descrição e descrição original;
- valor e moeda;
- data;
- categoria e identificador de categoria;
- conta de origem;
- status;
- tipo/operação;
- dados de cartão e parcelas, quando disponíveis.

## Regras importantes de integração

1. Não armazenar dados pessoais desnecessários, como CPF presente em metadados de pagamento.
2. Diferenciar `POSTED` e `PENDING`.
3. Não contar transferências entre contas próprias como nova receita ou despesa.
4. Evitar dupla contagem entre compra, parcelas, fatura e pagamento de fatura.
5. Criar uma chave idempotente para impedir duplicação na importação.
6. Aplicar as regras personalizadas do Klar sem perder a origem da categoria fornecida pelo banco.

## Segurança

Credenciais devem ficar em variáveis de ambiente. Não colocar chaves, tokens ou IDs de conexão privados no código-fonte ou na documentação pública.
