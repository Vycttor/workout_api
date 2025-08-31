# API com FastAPI e PostgreSQL

Uma API RESTful desenvolvida em FastAPI, com suporte a PostgreSQL, SQLAlchemy e Alembic para migrações.

## Mentoria

Projeto criado durante estudos e prática de desenvolvimento com FastAPI, aplicando conceitos modernos de APIs assíncronas e banco de dados relacional.

## Tecnologias

- Python 3

- FastAPI

- Uvicorn (ASGI server)

- SQLAlchemy (ORM)

 - Alembic (migrações de banco)

- PostgreSQL

 - Docker & Docker Compose

- Pydantic (validação de dados)

## O que aprendi e apliquei

- Criação de APIs REST com FastAPI

- Estrutura de projeto escalável para microserviços

- Validação de dados com Pydantic

- Persistência com SQLAlchemy ORM

- Migrations automatizadas com Alembic

- Conexão assíncrona ao banco com asyncpg

- Uso de Docker Compose para levantar banco e app juntos

- Automação de tarefas comuns via Makefile

## Funcionalidades

- CRUD de recursos (exemplo: usuários, contas, etc.)
- Validação de dados de entrada
- Persistência em PostgreSQL
- Migrações versionadas com Alembic
- Execução em containers com Docker

## Como executar
### Clonar o repositório
```
https://github.com/Vycttor/workout_api.git
````

## Subir com Docker Compose

```
docker-compose up --build
```
## A API estará disponível em:
````
-> http://localhost:8000

Documentação automática (Swagger/OpenAPI)

Swagger http://127.0.0.1:8000/docs
````
## License

[MIT](https://choosealicense.com/licenses/mit/)