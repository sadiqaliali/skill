---
name: fastapi
description: Create FastAPI projects, from a simple "Hello World" to a professional, production-ready application with authentication, database migrations, and more.
---

# FastAPI Project Creator

## Overview

This skill helps you create new FastAPI projects. It provides two templates:

1.  **Hello World**: A minimal, single-file FastAPI application.
2.  **Professional Project**: A feature-rich, production-ready FastAPI project with a professional layout, authentication, database migrations, and an agent interface.

This skill is composed of several sub-skills that handle different aspects of the project:

-   `fastapi_project_architect`: Defines the project structure and architecture.
-   `fastapi_auth_security`: Implements authentication and security.
-   `fastapi_database_engineer`: Manages the database integration with SQLModel and Alembic.
-   `fastapi_agent_interface`: Provides an interface for AI agents.

## Getting Started

Based on the user's request, choose the appropriate template.

### Hello World Template

If the user asks for a simple, minimal, or "hello world" FastAPI application, use the `hello-world` asset.

**Usage:**

1.  Copy the contents of the `assets/hello-world` directory to the user's desired project location.
2.  The main application code is in `main.py`.
3.  To run the application: `uvicorn main:app --reload`

### Professional Project Template

If the user asks for a more complex, structured, or "professional" FastAPI application, use the `professional-project` asset.

**Project Structure:**

The `professional-project` template has the following structure:

```
.
├── app/
│   ├── __init__.py
│   ├── main.py             # Main FastAPI application
│   ├── database.py         # Database connection and session management
│   ├── models/             # SQLModel models (item.py, user.py)
│   ├── routers/            # API routers (auth.py, items.py, agent.py)
│   ├── services/           # Business logic (item_service.py, user_service.py)
│   └── core/               # Core components (security.py, dependencies.py)
├── config/
│   └── settings.py         # Configuration loading
├── migrations/             # Alembic database migrations
│   ├── versions/
│   └── env.py
├── .env.example            # Example environment variables
├── alembic.ini             # Alembic configuration
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

**Features:**

-   **Authentication**: JWT-based authentication with password hashing.
-   **Database**: SQLModel for data modeling and Alembic for migrations.
-   **Architecture**: 3-tier architecture with a clear separation of concerns.
-   **Agent Interface**: SSE streaming endpoint for long-running tasks.
-   **Configuration**: Centralized configuration management with Pydantic settings.

**Usage:**

1.  Copy the contents of the `assets/professional-project` directory to the user's desired project location.
2.  Explain the project structure and features to the user.
3.  Instruct the user to follow the instructions in the `README.md` file to set up and run the project, including running the database migrations.

## Assets

This skill includes the following assets:

-   `assets/hello-world/`: A minimal FastAPI application.
-   `assets.professional-project/`: A structured, production-ready FastAPI project.