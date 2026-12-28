
from database.conexao import conectar


def listar_categorias(entidade_id, incluir_inativas=False):

    conexao = conectar()

    consulta = """
        SELECT
            id,
            entidade_id,
            nome,
            tipo,
            ativa,
            categoria_pai_id
        FROM categorias
        WHERE entidade_id = ?
    """

    parametros = [entidade_id]

    if not incluir_inativas:
        consulta += " AND ativa = 1"

    consulta += " ORDER BY tipo, nome"

    categorias = conexao.execute(
        consulta,
        parametros
    ).fetchall()

    conexao.close()

    return [dict(categoria) for categoria in categorias]


def cadastrar_categoria(
    entidade_id,
    nome,
    tipo,
    categoria_pai_id=None
):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome da categoria é obrigatório.")

    tipos_validos = [
        "Receita",
        "Despesa Fixa",
        "Despesa Variável",
        "Investimento",
        "Outros"
    ]

    if tipo not in tipos_validos:
        raise ValueError("Tipo de categoria inválido.")

    conexao = conectar()

    try:
        # Validar categoria superior, se informada
        if categoria_pai_id is not None:
            categoria_pai = conexao.execute("""
                SELECT entidade_id, tipo
                FROM categorias
                WHERE id = ?
            """, (categoria_pai_id,)).fetchone()

            if categoria_pai is None:
                raise ValueError("Categoria superior não encontrada.")

            if categoria_pai["entidade_id"] != entidade_id:
                raise ValueError(
                    "A categoria superior pertence a outra entidade."
                )

            if categoria_pai["tipo"] != tipo:
                raise ValueError(
                    "A subcategoria deve ter o mesmo tipo da categoria superior."
                )

        cursor = conexao.execute("""
            INSERT INTO categorias (
                entidade_id,
                nome,
                tipo,
                categoria_pai_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            entidade_id,
            nome,
            tipo,
            categoria_pai_id
        ))

        conexao.commit()

        return cursor.lastrowid

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


def editar_categoria(
    categoria_id,
    nome,
    tipo,
    categoria_pai_id=None
):
    nome = nome.strip()

    if not nome:
        raise ValueError("O nome da categoria é obrigatório.")

    tipos_validos = [
        "Receita",
        "Despesa Fixa",
        "Despesa Variável",
        "Investimento",
        "Outros"
    ]

    if tipo not in tipos_validos:
        raise ValueError("Tipo de categoria inválido.")

    conexao = conectar()

    try:
        categoria = conexao.execute("""
            SELECT entidade_id
            FROM categorias
            WHERE id = ?
        """, (categoria_id,)).fetchone()

        if categoria is None:
            raise ValueError("Categoria não encontrada.")

        entidade_id = categoria["entidade_id"]

        if categoria_pai_id == categoria_id:
            raise ValueError("Uma categoria não pode ser superior a si mesma.")

        if categoria_pai_id is not None:
            pai = conexao.execute("""
                SELECT entidade_id, tipo
                FROM categorias
                WHERE id = ?
            """, (categoria_pai_id,)).fetchone()

            if pai is None:
                raise ValueError("Categoria superior não encontrada.")

            if pai["entidade_id"] != entidade_id:
                raise ValueError(
                    "A categoria superior pertence a outra entidade.")

            if pai["tipo"] != tipo:
                raise ValueError("As categorias devem ter o mesmo tipo.")

            descendentes = conexao.execute("""
                WITH RECURSIVE arvore(id) AS (
                    SELECT id FROM categorias
                    WHERE categoria_pai_id = ?

                    UNION ALL

                    SELECT c.id
                    FROM categorias c
                    INNER JOIN arvore a
                        ON c.categoria_pai_id = a.id
                )
                SELECT id FROM arvore
            """, (categoria_id,)).fetchall()

            if categoria_pai_id in [item["id"] for item in descendentes]:
                raise ValueError(
                    "Não é possível criar uma hierarquia circular.")

        conexao.execute("""
            UPDATE categorias
            SET nome = ?,
                tipo = ?,
                categoria_pai_id = ?
            WHERE id = ?
        """, (
            nome,
            tipo,
            categoria_pai_id,
            categoria_id
        ))

        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


def desativar_categoria(categoria_id):

    conexao = conectar()

    try:
        categoria = conexao.execute("""
            SELECT id
            FROM categorias
            WHERE id = ?
        """, (categoria_id,)).fetchone()

        if categoria is None:
            raise ValueError("Categoria não encontrada.")

        subcategorias_ativas = conexao.execute("""
            SELECT id
            FROM categorias
            WHERE categoria_pai_id = ?
            AND ativa = 1
        """, (categoria_id,)).fetchone()

        if subcategorias_ativas:
            raise ValueError(
                "Não é possível desativar uma categoria "
                "que possui subcategorias ativas."
            )

        conexao.execute("""
            UPDATE categorias
            SET ativa = 0
            WHERE id = ?
        """, (categoria_id,))

        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


def reativar_categoria(categoria_id):

    conexao = conectar()

    try:
        categoria = conexao.execute("""
            SELECT id, categoria_pai_id
            FROM categorias
            WHERE id = ?
        """, (categoria_id,)).fetchone()

        if categoria is None:
            raise ValueError("Categoria não encontrada.")

        if categoria["categoria_pai_id"] is not None:

            categoria_pai = conexao.execute("""
                SELECT ativa
                FROM categorias
                WHERE id = ?
            """, (categoria["categoria_pai_id"],)).fetchone()

            if categoria_pai is None or categoria_pai["ativa"] == 0:
                raise ValueError(
                    "Não é possível reativar uma subcategoria "
                    "com a categoria principal inativa."
                )

        conexao.execute("""
            UPDATE categorias
            SET ativa = 1
            WHERE id = ?
        """, (categoria_id,))

        conexao.commit()

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()
