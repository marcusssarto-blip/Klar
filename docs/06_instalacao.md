# 6. Instalação e execução

## Requisitos

- Windows, macOS ou Linux.
- Python 3.10 ou superior (recomendado usar a mesma versão validada no ambiente de desenvolvimento).
- Git.
- Acesso à internet para instalar dependências.

## Windows — PowerShell

Clone o repositório e entre na pasta:

```powershell
git clone URL_DO_REPOSITORIO
cd Klar
```

Crie e ative o ambiente virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Crie sua configuração local a partir do modelo:

```powershell
Copy-Item .env.example .env
```

Preencha as variáveis necessárias no `.env`, sem compartilhar esse arquivo.

Execute a interface:

```powershell
streamlit run klar_bank.py
```

O Streamlit normalmente disponibiliza a aplicação em `http://localhost:8501`.

## Banco de dados

A conexão espera o arquivo SQLite em `database/financeiro.db`. A estrutura inicial deve ser criada pelo script `database/estrutura.py` do projeto original. Esse arquivo não foi reconstruído nesta distribuição porque sua implementação integral não estava disponível.

Depois de criar a estrutura-base, execute a migração:

```powershell
python migrations/001_regras_classificacao.py
```

A migração depende das tabelas `entidades` e `categorias` já existentes.

## Observação

Esta documentação descreve a base de desenvolvimento. A sincronização Pluggy, classificação automática e indicadores reais ainda não estão prontos para uso em produção.
