
from database.conexao import conectar


# ============================================================
# 1. LISTAR MOVIMENTAÇÕES
# ============================================================

def listar_movimentacoes(entidade_id):

    conexao = conectar()

    try:
        movimentacoes = conexao.execute("""
            SELECT
                m.id,
                m.data_movimentacao,
                m.descricao,
                m.valor_total_centavos,
                m.forma_pagamento,
                c.nome AS categoria,
                c.tipo AS tipo_categoria

            FROM movimentacoes m

            JOIN categorias c
                ON m.categoria_id = c.id

            WHERE m.entidade_id = ?

            ORDER BY m.data_movimentacao DESC
        """, (entidade_id,)).fetchall()

        return [dict(m) for m in movimentacoes]

    finally:
        conexao.close()


# ============================================================
# 2. CADASTRAR MOVIMENTAÇÃO
# ============================================================

def cadastrar_movimentacao(
    entidade_id,
    categoria_id,
    descricao,
    data_movimentacao,
    valor_centavos,
    forma_pagamento,
    conta_id=None,
    observacao=None
):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        # ----------------------------------------------------
        # 2.1. Validar categoria
        # ----------------------------------------------------

        categoria = cursor.execute("""
            SELECT id
            FROM categorias
            WHERE id = ?
              AND entidade_id = ?
              AND ativa = 1
        """, (categoria_id, entidade_id)).fetchone()

        if not categoria:
            raise ValueError(
                "Categoria inexistente, inativa ou pertencente a outra entidade."
            )

        # ----------------------------------------------------
        # 2.2. Validar conta
        # ----------------------------------------------------

        if conta_id is not None:

            conta = cursor.execute("""
                SELECT id
                FROM contas
                WHERE id = ?
                  AND entidade_id = ?
                  AND ativa = 1
            """, (conta_id, entidade_id)).fetchone()

            if not conta:
                raise ValueError(
                    "Conta inexistente, inativa ou pertencente a outra entidade."
                )

        # ----------------------------------------------------
        # 2.3. Validar forma de pagamento
        # ----------------------------------------------------

        formas_validas = ["Conta", "Dinheiro", "Outro"]

        if forma_pagamento not in formas_validas:
            raise ValueError("Forma de pagamento inválida.")

        if forma_pagamento == "Conta" and conta_id is None:
            raise ValueError("Informe a conta utilizada.")

        # ----------------------------------------------------
        # 2.4. Validar valor e descrição
        # ----------------------------------------------------

        if valor_centavos <= 0:
            raise ValueError("O valor deve ser maior que zero.")

        if not descricao or not descricao.strip():
            raise ValueError("Informe uma descrição.")

        # ----------------------------------------------------
        # 2.5. Inserir movimentação
        # ----------------------------------------------------

        cursor.execute("""
            INSERT INTO movimentacoes (
                entidade_id,
                categoria_id,
                conta_id,
                descricao,
                data_movimentacao,
                valor_total_centavos,
                forma_pagamento,
                quantidade_parcelas,
                parcelas_pagas,
                observacao
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0, ?)
        """, (
            entidade_id,
            categoria_id,
            conta_id,
            descricao.strip(),
            data_movimentacao,
            valor_centavos,
            forma_pagamento,
            observacao
        ))

        movimentacao_id = cursor.lastrowid

        conexao.commit()

        return movimentacao_id

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


# ============================================================
# 3. EDITAR MOVIMENTAÇÃO
# ============================================================

def editar_movimentacao(
    movimentacao_id,
    categoria_id,
    descricao,
    data_movimentacao,
    valor_centavos,
    forma_pagamento,
    conta_id=None,
    observacao=None
):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        # ----------------------------------------------------
        # 3.1. Verificar se a movimentação existe
        # ----------------------------------------------------

        movimentacao = cursor.execute("""
            SELECT
                id,
                entidade_id,
                cartao_id,
                forma_pagamento

            FROM movimentacoes

            WHERE id = ?
        """, (movimentacao_id,)).fetchone()

        if not movimentacao:
            raise ValueError("Movimentação não encontrada.")

        # ----------------------------------------------------
        # 3.2. Proteger compras de cartão de crédito
        # ----------------------------------------------------

        if (
            movimentacao["cartao_id"] is not None
            or movimentacao["forma_pagamento"] == "Cartão de crédito"
        ):
            raise ValueError(
                "Compras de cartão de crédito devem ser editadas pelo módulo de cartões."
            )

        entidade_id = movimentacao["entidade_id"]

        # ----------------------------------------------------
        # 3.3. Verificar parcelas vinculadas
        # ----------------------------------------------------

        parcelas = cursor.execute("""
            SELECT id
            FROM parcelas
            WHERE movimentacao_id = ?
        """, (movimentacao_id,)).fetchone()

        if parcelas:
            raise ValueError(
                "Não é possível editar uma movimentação com parcelas vinculadas."
            )

        # ----------------------------------------------------
        # 3.4. Validar categoria
        # ----------------------------------------------------

        categoria = cursor.execute("""
            SELECT id
            FROM categorias
            WHERE id = ?
              AND entidade_id = ?
              AND ativa = 1
        """, (categoria_id, entidade_id)).fetchone()

        if not categoria:
            raise ValueError("Categoria inválida para esta entidade.")

        # ----------------------------------------------------
        # 3.5. Validar conta
        # ----------------------------------------------------

        if conta_id is not None:

            conta = cursor.execute("""
                SELECT id
                FROM contas
                WHERE id = ?
                  AND entidade_id = ?
                  AND ativa = 1
            """, (conta_id, entidade_id)).fetchone()

            if not conta:
                raise ValueError("Conta inválida para esta entidade.")

        # ----------------------------------------------------
        # 3.6. Validar forma de pagamento
        # ----------------------------------------------------

        formas_validas = ["Conta", "Dinheiro", "Outro"]

        if forma_pagamento not in formas_validas:
            raise ValueError("Forma de pagamento inválida.")

        if forma_pagamento == "Conta" and conta_id is None:
            raise ValueError("Informe a conta utilizada.")

        # ----------------------------------------------------
        # 3.7. Validar valor e descrição
        # ----------------------------------------------------

        if valor_centavos <= 0:
            raise ValueError("O valor deve ser maior que zero.")

        if not descricao or not descricao.strip():
            raise ValueError("Informe uma descrição.")

        # ----------------------------------------------------
        # 3.8. Atualizar movimentação
        # ----------------------------------------------------

        cursor.execute("""
            UPDATE movimentacoes

            SET
                categoria_id = ?,
                conta_id = ?,
                descricao = ?,
                data_movimentacao = ?,
                valor_total_centavos = ?,
                forma_pagamento = ?,
                observacao = ?

            WHERE id = ?
        """, (
            categoria_id,
            conta_id,
            descricao.strip(),
            data_movimentacao,
            valor_centavos,
            forma_pagamento,
            observacao,
            movimentacao_id
        ))

        conexao.commit()

        return True

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


# ============================================================
# 4. EXCLUIR MOVIMENTAÇÃO
# ============================================================

def excluir_movimentacao(movimentacao_id):

    conexao = conectar()
    cursor = conexao.cursor()

    try:

        # ----------------------------------------------------
        # 4.1. Verificar se a movimentação existe
        # ----------------------------------------------------

        movimentacao = cursor.execute("""
            SELECT
                id,
                cartao_id,
                forma_pagamento

            FROM movimentacoes

            WHERE id = ?
        """, (movimentacao_id,)).fetchone()

        if not movimentacao:
            raise ValueError("Movimentação não encontrada.")

        # ----------------------------------------------------
        # 4.2. Proteger compras de cartão de crédito
        # ----------------------------------------------------

        if (
            movimentacao["cartao_id"] is not None
            or movimentacao["forma_pagamento"] == "Cartão de crédito"
        ):
            raise ValueError(
                "Compras de cartão de crédito devem ser excluídas pelo módulo de cartões."
            )

        # ----------------------------------------------------
        # 4.3. Verificar parcelas vinculadas
        # ----------------------------------------------------

        parcelas = cursor.execute("""
            SELECT id
            FROM parcelas
            WHERE movimentacao_id = ?
        """, (movimentacao_id,)).fetchone()

        if parcelas:
            raise ValueError(
                "Não é possível excluir uma movimentação com parcelas vinculadas."
            )

        # ----------------------------------------------------
        # 4.4. Excluir movimentação
        # ----------------------------------------------------

        cursor.execute("""
            DELETE FROM movimentacoes
            WHERE id = ?
        """, (movimentacao_id,))

        conexao.commit()

        return True

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()
