# Klar — Gestão Financeira Pessoal e Empresarial

> Projeto em desenvolvimento. Esta versão representa a base documentada do Klar, não uma versão de produção.

O **Klar** é uma aplicação financeira desenvolvida em Python, com interface Streamlit e banco de dados SQLite. A proposta é centralizar o acompanhamento financeiro de Pessoa Física (PF) e Pessoa Jurídica (PJ), importar movimentações por meio da integração com a Pluggy e permitir classificação de lançamentos com regras personalizadas.

## Status atual

- [x] Interface inicial em Streamlit.
- [x] Banco SQLite e função central de conexão.
- [x] Estrutura inicial de entidades, contas, categorias, cartões, faturas, movimentações e parcelas.
- [x] Serviços de categorias e movimentações implementados no projeto original.
- [x] Conexão com a API Pluggy testada em ambiente de desenvolvimento.
- [x] Migração `001_regras_classificacao.py` criada e executada.
- [ ] Importação/sincronização de transações Pluggy para o banco Klar.
- [ ] Classificação automática integrada ao fluxo de importação.
- [ ] Indicadores e saldos calculados a partir de movimentações reais.
- [ ] Testes automatizados e preparação para produção.

**Atenção:** a conexão Pluggy foi testada, mas a sincronização de transações com o banco Klar ainda não está implementada. Os valores exibidos na interface inicial são demonstrativos.

## Funcionalidades planejadas

- Visão geral financeira consolidada.
- Separação entre PF e PJ.
- Cadastro e manutenção de categorias e subcategorias.
- Cadastro e manutenção de movimentações.
- Integração Open Finance via Pluggy.
- Tratamento distinto de transações efetivadas e pendentes.
- Regras personalizadas de classificação por entidade e identificador.
- Visão de cartões, faturas e parcelas.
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
├── requirements.txt
├── .gitignore
├── .env.example
├── klar_bank.py
├── database/
│   └── conexao.py
├── migrations/
│   └── 001_regras_classificacao.py
├── docs/
│   ├── 01_visao_geral.md
│   ├── 02_arquitetura.md
│   ├── 03_banco_de_dados.md
│   ├── 04_regras_de_negocio.md
│   ├── 05_integracao_pluggy.md
│   └── 06_instalacao.md
└── services/
    └── README.md
```

Os módulos `services/categorias.py`, `services/movimentacoes.py`, `database/estrutura.py` e os scripts de integração foram implementados ou utilizados no ambiente local, mas seus conteúdos integrais não estão disponíveis no material desta exportação. Eles não foram recriados artificialmente. Devem ser copiados do projeto local para o repositório, preservando a versão validada.

## Instalação rápida

Consulte [`docs/06_instalacao.md`](docs/06_instalacao.md).

## Segurança

- Nunca publique `.env`, tokens, chaves de API, banco de dados pessoal, extratos ou backups.
- Use `.env.example` apenas como modelo, sem credenciais reais.
- Mantenha o repositório privado enquanto houver dados, integrações ou configurações sensíveis em desenvolvimento.
- Não inclua o arquivo `database/financeiro.db`.

## Licença

Ainda não definida. Defina uma licença antes de permitir reutilização ou distribuição do código.
