---
name: fastapi_project_architect
description: This skill defines the architectural standards for FastAPI projects, including 3-tier architecture, folder structure, and application boundaries.
---

# FastAPI Project Architect

## Responsibility

This skill is responsible for establishing a robust and scalable project structure for FastAPI applications. It promotes a clean separation of concerns and follows industry best practices.

### 3-Tier Architecture

The project is structured into three main layers:

1.  **Presentation Layer (`routers`)**: Handles HTTP requests and responses. It's responsible for parsing incoming data, calling the appropriate business logic, and formatting the response.
2.  **Business Logic Layer (`services`)**: Contains the core application logic. It orchestrates data from different sources, performs calculations, and enforces business rules.
3.  **Data Access Layer (`models`, `database`)**: Manages the interaction with the database. It includes the data models and the logic for creating, reading, updating, and deleting data.

### Folder Structure

A standardized folder structure is used to ensure consistency and maintainability:

```
.
├── app/
│   ├── __init__.py
│   ├── main.py             # Main FastAPI application
│   ├── database.py         # Database connection and session management
│   ├── models/             # SQLModel models
│   ├── routers/            # API routers (presentation)
│   ├── services/           # Business logic
│   └── core/               # Core components (e.g., security)
├── config/
│   └── settings.py         # Configuration loading
├── migrations/             # Alembic database migrations
├── .env.example            # Example environment variables
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

### Application Boundaries

-   **`main.py`**: The entry point of the application. It should only be responsible for initializing the FastAPI app, including routers, and any application-level middleware.
-   **Routers**: Should not contain any business logic. They are responsible for request validation and calling service functions.
-   **Services**: Should not directly access the database. They should use the data access layer (e.g., through repository patterns, though not explicitly implemented in this version for simplicity).
-   **Database**: The `database.py` module manages the database connection and session. Alembic is used for managing database schema changes (migrations).
