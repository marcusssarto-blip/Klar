# Manifesto desta exportação

Esta distribuição foi montada a partir dos códigos integrais e decisões técnicas que estavam disponíveis no histórico do projeto.

## Incluídos com implementação conhecida

- `klar_bank.py`: interface Streamlit conforme código integral compartilhado.
- `database/conexao.py`: conexão SQLite conforme código integral compartilhado.
- `migrations/001_regras_classificacao.py`: migração integral conforme código compartilhado.
- Documentação, README, requirements, `.gitignore` e `.env.example`.

## Não reconstruídos para evitar inventar código

- `database/estrutura.py`
- `services/categorias.py`
- `services/movimentacoes.py`
- scripts de teste Pluggy e integração definitiva
- `services/classificacao.py`
- `services/sincronizacao.py`

Os serviços de categorias e movimentações existem no projeto local e foram descritos no histórico, mas o conteúdo integral dos arquivos não estava disponível para reprodução fiel nesta exportação. Copie os arquivos originais para manter a implementação validada.

## Antes do primeiro push

1. Copie os módulos locais ausentes.
2. Confirme que o `.env` e o banco SQLite não estão no staging do Git.
3. Revise o diff e faça o primeiro commit apenas depois da conferência.
