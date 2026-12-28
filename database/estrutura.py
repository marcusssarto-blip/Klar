
from database.conexao import conectar


def criar_tabelas():

    conexao = conectar()
    cursor = conexao.cursor()

    # Tabela de entidades: PF e PJ
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS entidades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            tipo TEXT NOT NULL CHECK (tipo IN ('PF', 'PJ')),
            ativa INTEGER NOT NULL DEFAULT 1
        )
    """)

    # Tabela de contas bancárias
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entidade_id INTEGER NOT NULL,
            nome TEXT NOT NULL,
            banco TEXT,
            tipo_conta TEXT,
            saldo_inicial REAL NOT NULL DEFAULT 0,
            ativa INTEGER NOT NULL DEFAULT 1,

            FOREIGN KEY (entidade_id)
                REFERENCES entidades(id)
        )
    """)

    # Cadastrar PF e PJ, caso ainda não existam
    cursor.execute("""
        INSERT OR IGNORE INTO entidades (nome, tipo)
        VALUES
            ('Pessoa Física', 'PF'),
            ('Pessoa Jurídica', 'PJ')


    """)

    # Tabela de categorias financeiras
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entidade_id INTEGER NOT NULL,
            nome TEXT NOT NULL,
            tipo TEXT NOT NULL CHECK (
                tipo IN (
                    'Receita',
                    'Despesa Fixa',
                    'Despesa Variável',
                    'Investimento',
                    'Outros'
                )
            ),
            ativa INTEGER NOT NULL DEFAULT 1,

            FOREIGN KEY (entidade_id)
                REFERENCES entidades(id),

            UNIQUE (entidade_id, nome, tipo)
        )
    """)

    # Adicionar suporte a subcategorias
    colunas = [
        coluna["name"]
        for coluna in cursor.execute(
            "PRAGMA table_info(categorias)"
        ).fetchall()
    ]

    if "categoria_pai_id" not in colunas:
        cursor.execute("""
            ALTER TABLE categorias
            ADD COLUMN categoria_pai_id INTEGER
            REFERENCES categorias(id)
        """)

    # Cadastrar contas bancárias sem duplicar
    cursor.execute("""
        INSERT INTO contas (
            entidade_id,
            nome,
            banco,
            tipo_conta,
            saldo_inicial
        )
        SELECT 1, 'Nubank PF', 'Nubank', 'Corrente', 0
        WHERE NOT EXISTS (
            SELECT 1 FROM contas
            WHERE entidade_id = 1
        )
    """)

    cursor.execute("""
        INSERT INTO contas (
            entidade_id,
            nome,
            banco,
            tipo_conta,
            saldo_inicial
        )
        SELECT 2, 'Nubank PJ', 'Nubank', 'Corrente', 0
        WHERE NOT EXISTS (
            SELECT 1 FROM contas
            WHERE entidade_id = 2
        )
    """)

    # Tabela de cartões de crédito
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cartoes_credito (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entidade_id INTEGER NOT NULL,
            conta_pagamento_id INTEGER NOT NULL,
            nome TEXT NOT NULL,
            dia_fechamento INTEGER NOT NULL
                CHECK (dia_fechamento BETWEEN 1 AND 31),
            dia_vencimento INTEGER NOT NULL
                CHECK (dia_vencimento BETWEEN 1 AND 31),
            ativa INTEGER NOT NULL DEFAULT 1,

            FOREIGN KEY (entidade_id)
                REFERENCES entidades(id),

            FOREIGN KEY (conta_pagamento_id)
                REFERENCES contas(id),

            UNIQUE (entidade_id, nome)
        )
    """)

    # Tabela de faturas do cartão de crédito
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cartao_id INTEGER NOT NULL,

            ano_referencia INTEGER NOT NULL,
            mes_referencia INTEGER NOT NULL
                CHECK (mes_referencia BETWEEN 1 AND 12),

            data_fechamento TEXT NOT NULL,
            data_vencimento TEXT NOT NULL,

            valor_total_centavos INTEGER NOT NULL DEFAULT 0,
            valor_pago_centavos INTEGER NOT NULL DEFAULT 0,

            status TEXT NOT NULL DEFAULT 'Aberta'
                CHECK (status IN ('Aberta', 'Fechada', 'Paga')),

            data_pagamento TEXT,

            FOREIGN KEY (cartao_id)
                REFERENCES cartoes_credito(id),

            UNIQUE (cartao_id, ano_referencia, mes_referencia)
        )
    """)

        # Tabela de movimentações financeiras
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimentacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            entidade_id INTEGER NOT NULL,
            categoria_id INTEGER NOT NULL,

            conta_id INTEGER,
            cartao_id INTEGER,

            descricao TEXT NOT NULL,
            data_movimentacao TEXT NOT NULL,

            valor_total_centavos INTEGER NOT NULL
                CHECK (valor_total_centavos > 0),

            forma_pagamento TEXT NOT NULL
                CHECK (
                    forma_pagamento IN (
                        'Conta',
                        'Cartão de crédito',
                        'Dinheiro',
                        'Outro'
                    )
                ),

            quantidade_parcelas INTEGER NOT NULL DEFAULT 1
                CHECK (quantidade_parcelas >= 1),

            parcelas_pagas INTEGER NOT NULL DEFAULT 0
                CHECK (
                    parcelas_pagas >= 0
                    AND parcelas_pagas <= quantidade_parcelas
                ),

            observacao TEXT,

            criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (entidade_id)
                REFERENCES entidades(id),

            FOREIGN KEY (categoria_id)
                REFERENCES categorias(id),

            FOREIGN KEY (conta_id)
                REFERENCES contas(id),

            FOREIGN KEY (cartao_id)
                REFERENCES cartoes_credito(id)
        )
    """)

        # Tabela de parcelas das movimentações
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parcelas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            movimentacao_id INTEGER NOT NULL,
            fatura_id INTEGER,

            numero_parcela INTEGER NOT NULL,
            valor_centavos INTEGER NOT NULL
                CHECK (valor_centavos > 0),

            data_vencimento TEXT NOT NULL,

            status TEXT NOT NULL DEFAULT 'Pendente'
                CHECK (
                    status IN (
                        'Pendente',
                        'Paga',
                        'Cancelada'
                    )
                ),

            data_pagamento TEXT,

            FOREIGN KEY (movimentacao_id)
                REFERENCES movimentacoes(id),

            FOREIGN KEY (fatura_id)
                REFERENCES faturas(id),

            UNIQUE (movimentacao_id, numero_parcela)
        )
    """)

    conexao.commit()
    conexao.close()

    print("Estrutura inicial do Klar criada com sucesso!")


if __name__ == "__main__":
    criar_tabelas()
