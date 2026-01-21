---
name: docker-fastapi-containerizer
description: |
  Guides and builds Docker configurations for Python/FastAPI applications, from basic containerization to production deployments.
  Use when users need to containerize Python/FastAPI applications, including Dockerfile creation (dev/prod), docker-compose setup, environment variable management, database integration, and production patterns. Focuses on compatibility with low-spec systems and excludes Kubernetes orchestration.
allowed-tools: Read, Grep, Glob, Bash, Task
---

# Dockerize Your Python/FastAPI Application

This skill guides you through containerizing your Python/FastAPI applications using Docker. It covers everything from setting up a basic development environment to deploying a production-ready application, keeping in mind the needs of developers with lower-spec systems.

## Supported Use Cases

- **Basic Containerization**: Quickly get a simple FastAPI app running in a Docker container.
- **Development Environment Setup**: Create a Dockerfile and `docker-compose.yml` for a smooth local development experience.
- **Production Deployment**: Build optimized Docker images for production, including multi-stage builds and security best practices.
- **Database Integration**: Set up Docker containers for databases (e.g., PostgreSQL, MySQL) and connect your FastAPI application.
- **Environment Variable Management**: Implement secure and flexible ways to manage configuration.

## What This Skill Does NOT Do

- **Kubernetes Orchestration**: This skill does not cover Kubernetes or other advanced orchestration platforms.
- **Complex Networking Setup**: Advanced Docker networking configurations beyond basic container communication.
- **Performance Tuning for High-Spec Systems**: Focus is on efficiency for lower-spec environments.

## Core Concepts

### Dockerfile

-   **Development Dockerfile**: Optimized for fast rebuilds and debugging. Often includes live-reloading.
-   **Production Dockerfile**: Optimized for smaller image size, security, and performance. Typically uses multi-stage builds.

### `docker-compose.yml`

-   Defines and runs multi-container Docker applications.
-   Ideal for managing your application, database, and other services locally.

### Environment Variables

-   Crucial for configuring your application without hardcoding values.
-   Best practice: Use `.env` files with `docker-compose` and pass them to the container.

### Production Patterns

-   **Multi-stage builds**: Reduce final image size by using intermediate build images.
-   **Non-root user**: Run containers as a non-privileged user for enhanced security.
-   **Health Checks**: Configure Docker to check if your application is running correctly.

## Getting Started

### Step 1: Choose Your Use Case

Before we begin, decide what you want to achieve:

1.  **Quick Start (Hello World)**: Get a basic FastAPI app containerized.
2.  **Development Environment**: Set up for local development with hot-reloading and database.
3.  **Production Deployment**: Build an optimized image for deployment.

### Step 2: Provide Application Details

Based on your choice, I may ask for details such as:

-   Your project's file structure.
-   Your application's entry point (e.g., `main.py`).
-   Your application's dependencies (if not using `requirements.txt`).
-   The type of database you are using (if any).

### Step 3: Skill Action

I will then generate the necessary `Dockerfile`, `docker-compose.yml`, and provide instructions. For production, I will use multi-stage builds and other optimization techniques suitable for lower-spec systems.

## Examples

### Example 1: Basic FastAPI App Dockerfile

```dockerfile
# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Make port 80 available to the world outside this container
EXPOSE 80

# Define environment variable
ENV NAME World

# Run app.py when the container launches
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
```

### Example 2: Production-Ready Dockerfile (Multi-stage Build)

```dockerfile
# ---- Builder Stage ----
FROM python:3.9-slim as builder

WORKDIR /app

# Install build dependencies
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir poetry

# Copy project files and install dependencies using Poetry
COPY pyproject.toml poetry.lock* .
RUN poetry install --no-dev --no-root --directory .

# Copy application code
COPY . .
RUN poetry run python -m spacy download en_core_web_sm # Example for a spaCy model

# ---- Production Stage ----
FROM python:3.9-slim

WORKDIR /app

# Copy installed packages from the builder stage
COPY --from=builder /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY . .

# Expose the port the app runs on
EXPOSE 80

# Run the application using uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
```

### Example 3: `docker-compose.yml` for Development with PostgreSQL

```yaml
version: '3.8'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile.dev # Use a development Dockerfile
    ports:
      - "8000:80"
    volumes:
      - .:/app
      - ~/.cache/pip:/root/.cache/pip # Cache pip downloads
    env_file:
      - .env
    depends_on:
      - db
    command: uvicorn main:app --reload --host 0.0.0.0 --port 80

  db:
    image: postgres:13
    volumes:
      - postgres_data:/var/lib/postgresql/data/
    environment:
      POSTGRES_USER: fastapi_user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: fastapi_db

volumes:
  postgres_data:
```

## Important Considerations for Low-Spec Systems

-   **Smaller Base Images**: Prefer `-slim` or Alpine variants of Python images (e.g., `python:3.9-slim-buster` or `python:3.9-alpine`).
-   **Multi-stage Builds**: Essential for keeping the final production image lean.
-   **Minimize Layers**: Combine `RUN` commands where possible using `&&` to reduce image layers.
-   **Clean Up**: Remove unnecessary files and caches after installation (e.g., `rm -rf /var/lib/apt/lists/*` after `apt-get install`).
-   **Resource Limits**: When running containers, consider setting resource limits (CPU, memory) if your system is very constrained.
