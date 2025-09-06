# Projeto POO de Dados (Python + SQL)

Projeto funcional, simples de executar, focado em **POO**, com **Python** e **SQL** (MySQL compatível, usando SQLAlchemy).
Sem front‑end.

## Objetivo
Modelar um pequeno sistema de apoio a conteúdo de estudo com **Vídeos**, **Glossário** e **Arquivos/Links**, acessados por um **Usuário** (analista/engenheiro de dados).

Inclui:
- Diagrama de Classes (imagem gerada).
- Modelo ER (script SQL).
- Código Python com POO (encapsulamento, herança simples, polimorfismo por interface), repositório e serviços.
- Execução via CLI (`python main.py`) com logs e prints.
- Boas práticas: tipagem, docstrings, logging, tratamento de exceções, comentários.

## Requisitos
- Python 3.10+
- Instalar dependências:
```bash
pip install -r requirements.txt
```

## Banco de Dados
Por padrão usa **SQLite** local (arquivo `app.db`). Para usar **MySQL**, defina a variável de ambiente `DATABASE_URL`, por exemplo:
```
export DATABASE_URL=mysql+pymysql://usuario:senha@host:3306/projeto_poo
```
> O script `db/schema_mysql.sql` cria as tabelas no MySQL.

## Como executar
```bash
python main.py
```
O script cria o banco (se não existir), inclui dados de exemplo e executa operações de CRUD, exibindo resultados no console.

## Estrutura
```
projeto_poo_dados/
  main.py
  requirements.txt
  app/
    __init__.py
    models.py
    services.py
    repositories.py
    database.py
    utils.py
  db/
    schema_mysql.sql
  docs/
    diagrama_classes.png
```

## Teste rápido
- CRUD em Vídeos, Glossário e Arquivos
- Consulta agregada com Pandas (top N vídeos por duração)
- Export CSV (`exports/`)

---
Autor: Você (Wemerson)
