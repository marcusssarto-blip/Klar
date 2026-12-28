# Klar — Gestão Financeira Pessoal e Empresarial

> Projeto em desenvolvimento. Esta versão representa a base documentada do Klar, não uma versão de produção.

O **Klar** é uma aplicação financeira desenvolvida em Python, com interface Streamlit e banco de dados SQLite. A proposta é centralizar o acompanhamento financeiro de Pessoa Física (PF) e Pessoa Jurídica (PJ), importar movimentações por meio da integração com a Pluggy e permitir classificação de lançamentos com regras personalizadas.

## Status atual

- [x] Interface inicial em Streamlit.
- [x] Banco SQLite e função central de conexão.
- [x] Estrutura inicial de entidades, contas, categorias, cartões, faturas, movimentações e parcelas.
- [x] Serviços de categorias e movimentações implementados.
- [x] Conexão com a API Pluggy testada em ambiente de desenvolvimento.
- [x] Migração `001_regras_classificacao.py` criada e executada.
- [ ] Importação e sincronização de transações Pluggy para o banco Klar.
- [ ] Classificação automática integrada ao fluxo de importação.
- [ ] Indicadores e saldos calculados a partir de movimentações reais.
- [ ] Testes automatizados e preparação para produção.

**Atenção:** a conexão Pluggy foi testada, mas a sincronização de transações com o banco Klar ainda não está implementada. Os valores exibidos na interface inicial são demonstrativos.

## Funcionalidades estruturadas

- Separação financeira entre PF e PJ.
- Estrutura de contas bancárias.
- Cadastro, edição, consulta e desativação de categorias.
- Organização de categorias e subcategorias.
- Cadastro, edição, consulta e exclusão de movimentações.
- Estrutura inicial para cartões de crédito, faturas e parcelas.
- Estrutura inicial para regras personalizadas de classificação.

## Funcionalidades planejadas

- Visão geral financeira consolidada.
- Integração Open Finance via Pluggy.
- Importação e sincronização de transações bancárias.
- Tratamento distinto de transações efetivadas e pendentes.
- Classificação automática de lançamentos.
- Gestão completa de cartões, faturas e parcelas.
- Indicadores de receitas, despesas, saldos e investimentos.

## Tecnologias

- Python
- Streamlit
- SQLite
- Requests
- python-dotenv
- Pluggy API (integração em ambiente de testes)

## Estrutura do repositório

```text
Klar/
├── README.md
├── MANIFESTO_DA_EXPORTACAO.md
├── requirements.txt
├── .gitignore
├── .env.example
├── klar_bank.py
│
├── database/
│   ├── __init__.py
│   ├── conexao.py
│   └── estrutura.py
│
├── services/
│   ├── __init__.py
│   ├── README.md
│   ├── categorias.py
│   └── movimentacoes.py
│
├── migrations/
│   ├── __init__.py
│   └── 001_regras_classificacao.py
│
├── tests/
│   ├── inspecionar_banco.py
│   └── inspecionar_registros.py
│
└── docs/
    ├── 01_visao_geral.md
    ├── 02_arquitetura.md
    ├── 03_banco_de_dados.md
    ├── 04_regras_de_negocio.md
    ├── 05_integracao_pluggy.md
    └── 06_instalacao.md
```

## Instalação

Clone o repositório e instale as dependências:

```bash
pip install -r requirements.txt
```

Crie seu arquivo local `.env` a partir do modelo `.env.example` e preencha as variáveis necessárias.

## Inicialização do banco

```bash
python -m database.estrutura
```

## Executar a aplicação

```bash
streamlit run klar_bank.py
```

## Integração bancária

Foram realizados testes de autenticação e consulta à API Pluggy em ambiente de desenvolvimento.

A sincronização automática e a gravação das transações importadas no banco Klar ainda estão em desenvolvimento.

## Segurança

- Nunca publique `.env`, tokens ou chaves de API.
- Não inclua bancos de dados pessoais, extratos ou backups.
- Utilize `.env.example` apenas como modelo, sem credenciais reais.
- O arquivo `database/financeiro.db` não deve ser publicado.
- Mantenha o repositório privado enquanto o projeto estiver em desenvolvimento.

## Licença

Ainda não definida. Defina uma licença antes de permitir reutilização ou distribuição do código.
