# 2. Arquitetura

## Visão em camadas

- **Interface:** `klar_bank.py`, construída com Streamlit.
- **Serviços:** regras de aplicação para categorias, movimentações e, futuramente, classificação e sincronização.
- **Integrações:** comunicação com a API Pluggy/Open Finance.
- **Persistência:** SQLite, acessado por `database/conexao.py`.
- **Migrações:** alterações incrementais no esquema do banco em `migrations/`.

## Fluxo previsto

1. A interface solicita uma operação.
2. O serviço valida os dados e as regras de negócio.
3. O serviço consulta ou grava no SQLite.
4. Para dados bancários, a camada de integração consulta a Pluggy.
5. A sincronização transforma os dados externos para o modelo interno e evita importar o mesmo lançamento mais de uma vez.
6. A classificação aplica primeiro regras personalizadas ativas e, quando não houver regra, considera a categoria fornecida pelo provedor ou deixa o lançamento para revisão.

## Estrutura de pastas recomendada

```text
Klar/
├── klar_bank.py
├── database/
│   ├── conexao.py
│   └── estrutura.py
├── integrations/
│   └── pluggy.py
├── services/
│   ├── categorias.py
│   ├── movimentacoes.py
│   ├── classificacao.py
│   └── sincronizacao.py
├── migrations/
│   └── 001_regras_classificacao.py
├── tests/
├── docs/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

A estrutura acima descreve a arquitetura-alvo. Nem todos os módulos listados estão implementados nesta exportação.
