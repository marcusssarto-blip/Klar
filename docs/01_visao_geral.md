# 1. Visão geral do Klar

## Objetivo

O Klar é um sistema de gestão financeira pessoal e empresarial. A aplicação pretende reunir informações de Pessoa Física (PF) e Pessoa Jurídica (PJ), mantendo a separação entre as entidades e oferecendo uma visão consolidada quando necessário.

## Princípios do projeto

1. Separação clara entre PF e PJ.
2. Dados bancários importados devem ser rastreáveis à origem.
3. Evitar duplicidade de transações.
4. Diferenciar movimentações efetivadas de pendentes.
5. Permitir correção manual de categorias.
6. Aprender regras de classificação a partir das correções feitas pelo usuário.
7. Não alterar silenciosamente lançamentos históricos em massa.

## Situação funcional

A interface inicial existe, assim como a conexão SQLite e a estrutura inicial do banco. A conexão com a Pluggy foi validada em ambiente de teste. A sincronização definitiva com o banco local, os indicadores reais e a classificação automática integrada ainda estão pendentes.
