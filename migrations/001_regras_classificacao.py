import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from database.conexao import conectar


def executar_migracao():

    conexao = conectar()

    try:

        conexao.execute("""
            CREATE TABLE IF NOT EXISTS regras_classificacao (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                entidade_id INTEGER NOT NULL,

                identificador TEXT NOT NULL,

                tipo_identificador TEXT NOT NULL
                    CHECK (
                        tipo_identificador IN (
                            'descricao',
                            'estabelecimento'
                        )
                    ),

                categoria_id INTEGER NOT NULL,

                prioridade INTEGER NOT NULL DEFAULT 1,

                ativa INTEGER NOT NULL DEFAULT 1,

                criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (entidade_id)
                    REFERENCES entidades(id),

                FOREIGN KEY (categoria_id)
                    REFERENCES categorias(id),

                UNIQUE (
                    entidade_id,
                    identificador,
                    tipo_identificador
                )
            )
        """)

        conexao.commit()

        print("Migração executada com sucesso!")

    except Exception:

        conexao.rollback()
        raise

    finally:

        conexao.close()


if __name__ == "__main__":
    executar_migracao()
