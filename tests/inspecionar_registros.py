from database.conexao import conectar

conexao = conectar()

tabelas = [
    "entidades",
    "contas",
    "categorias",
    "cartoes_credito",
    "faturas",
    "movimentacoes",
    "parcelas"
]

for tabela in tabelas:

    resultado = conexao.execute(
        f"SELECT COUNT(*) AS total FROM {tabela}"
    ).fetchone()

    print(f"{tabela}: {resultado['total']} registros")

conexao.close()