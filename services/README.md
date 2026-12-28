# Camada de serviços

No projeto local existem implementações de serviços para categorias e movimentações:

- `categorias.py`: listagem, cadastro, edição, desativação e reativação de categorias; suporta hierarquia de categorias e tipos de classificação.
- `movimentacoes.py`: listagem, cadastro, edição e exclusão de movimentações; contém validações de integridade e restrições para operações relacionadas a cartão e parcelas.

Os códigos integrais desses dois módulos não foram incluídos nesta exportação porque não estão presentes no histórico disponível em sua totalidade. Para preservar exatamente a implementação já validada, copie os arquivos originais de `E:\App_Financeiro\services\` para esta pasta.

Módulos ainda planejados, não implementados nesta base:
- `classificacao.py`
- `sincronizacao.py`
- `integrations/pluggy.py` (a conexão foi testada em scripts locais; o módulo definitivo não foi confirmado).
