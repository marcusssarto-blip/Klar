from database.conexao import conectar

conexao = conectar()

tabelas = conexao.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

for tabela in tabelas:
    nome = tabela["name"]

    print(f"\n{'=' * 50}")
    print(f"TABELA: {nome}")
    print("=" * 50)

    colunas = conexao.execute(
        f"PRAGMA table_info({nome})"
    ).fetchall()

    for coluna in colunas:
        print(
            f"{coluna['name']} | "
            f"{coluna['type']} | "
            f"NOT NULL: {coluna['notnull']}"
        )

conexao.close()
