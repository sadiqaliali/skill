---
name: uv_environment_manager
description: This skill provides guidance on using `uv` for managing Python virtual environments and dependencies using `pyproject.toml` and `uv add`.
---

# `uv` Environment Manager

## Overview

This skill provides a set of commands and best practices for using `uv`, a fast Python package installer and resolver. It focuses on using `pyproject.toml` for dependency management, making projects compatible with modern Python packaging standards. Use this skill for all Python projects that require virtual environment creation and dependency management.

## Key `uv` Commands

### Creating a Virtual Environment

To create a new virtual environment, use the `uv venv` command. It's recommended to create the environment in a `.venv` directory within the project root.

**Command:**
```bash
uv venv
```

### Activating the Virtual Environment

Once the environment is created, you need to activate it.

**On Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**On macOS and Linux:**
```bash
source .venv/bin/activate
```

### Adding and Installing Dependencies (using `pyproject.toml`)

`uv` uses `pyproject.toml` to manage project dependencies.

1.  **Initialize `pyproject.toml`:** If you don't have one, you can create a basic `pyproject.toml` file manually or by using `uv init` (though often it's done manually for specific project types).

2.  **Add a new dependency:** To add a new package and automatically update `pyproject.toml`, use `uv add`.
    ```bash
    uv add <package_name>
    # Example: uv add fastapi
    # Example for specific version: uv add "uvicorn<0.27"
    ```
    To add a dependency that is only for development (e.g., `pytest`), use `--dev`:
    ```bash
    uv add <package_name> --dev
    # Example: uv add pytest --dev
    ```

3.  **Install/Synchronize all dependencies:** To install all dependencies listed in your `pyproject.toml` (both main and dev dependencies), use `uv sync`. This is similar to `pip install -r requirements.txt` but works with `pyproject.toml`.
    ```bash
    uv sync
    ```

### Running a Python script

To run a python script within the virtual environment without activating it, you can use `uv run`.

**Command:**
```bash
uv run -- python your_script.py
```

## Workflow for New Projects

1.  **Create a project directory.**
2.  **Navigate into the project directory.**
3.  **Create a `pyproject.toml` file** (see example below).
4.  **Create the virtual environment:** `uv venv`
5.  **Activate the virtual environment.**
6.  **Install dependencies** by using `uv add <package_name>` for each dependency, or `uv sync` if `pyproject.toml` is already populated.
7.  **Deactivate** the environment when you are done with `deactivate`.

## Example `pyproject.toml` structure:

```toml
[project]
name = "my-fastapi-app"
version = "0.1.0"
dependencies = [
    "fastapi",
    "uvicorn[standard]",
    "sqlmodel",
    "alembic",
    "pydantic-settings",
    "python-jose[cryptography]",
    "passlib[bcrypt]",
    "psycopg2-binary",
]

[tool.uv]
dev-dependencies = [
    "pytest",
    "httpx",
]
```