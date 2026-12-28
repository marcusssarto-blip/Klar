# 3. Banco de dados

O Klar utiliza SQLite. A conexão central está em `database/conexao.py`, que ativa `PRAGMA foreign_keys = ON` e configura o retorno das consultas como `sqlite3.Row`.

## Tabelas da estrutura inicial

| Tabela | Responsabilidade conhecida |
|---|---|
| `entidades` | Separar os contextos PF e PJ. |
| `contas` | Contas financeiras vinculadas às entidades. |
| `categorias` | Categorias e subcategorias; possui `categoria_pai_id`. |
| `cartoes_credito` | Cadastro de cartões. |
| `faturas` | Estrutura para faturas de cartão. |
| `movimentacoes` | Lançamentos financeiros. |
| `parcelas` | Parcelamentos vinculados às movimentações. |

## Migração 001 — regras de classificação

A tabela `regras_classificacao` contém:

- `id`: identificador da regra.
- `entidade_id`: escopo PF ou PJ.
- `identificador`: texto usado para reconhecer o lançamento.
- `tipo_identificador`: `descricao` ou `estabelecimento`.
- `categoria_id`: categoria definida pelo usuário.
- `prioridade`: ordem de aplicação.
- `ativa`: permite ativar/desativar a regra.
- `criado_em`: data de criação.

Há chaves estrangeiras para `entidades` e `categorias` e uma restrição de unicidade por entidade, identificador e tipo de identificador.

## Cuidados

O arquivo real `financeiro.db` é local e não deve ser versionado. A criação completa do banco depende do `database/estrutura.py` original, que deve ser preservado e incluído no repositório local.
