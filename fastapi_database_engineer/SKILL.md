---
name: fastapi_database_engineer
description: This skill manages the database integration for FastAPI projects, using SQLModel, Alembic for migrations, and ensuring compatibility with services like Neon.
---

# FastAPI Database Engineer

## Responsibility

This skill is responsible for all aspects of database integration, from data modeling to schema migrations.

### SQLModel

-   `SQLModel` is used as the ORM. It combines Pydantic and SQLAlchemy, providing a modern, type-hinted way to define data models.
-   Models are defined in the `app/models/` directory.

### Migrations-Ready Design (Alembic)

-   Database schema changes are managed by `Alembic`.
-   The project is pre-configured with Alembic, including a `migrations` directory and an `alembic.ini` file.
-   Instead of `Base.metadata.create_all()`, migrations are applied using `alembic upgrade head`.

**To create a new migration:**

```
alembic revision --autogenerate -m "Some descriptive message"
```

**To apply migrations:**

```
alembic upgrade head
```

### Neon-Compatible

-   The database connection string is configured via environment variables, making it easy to connect to a Neon PostgreSQL database.
-   The `psycopg2-binary` driver is included in the requirements.
-   The default `database_url` in the `.env.example` file is set up for a local PostgreSQL instance, but can be easily replaced with a Neon connection string.
-   The configuration in `config/settings.py` loads the database URL from the environment.
