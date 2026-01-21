---
name: fastapi_agent_interface
description: This skill provides an interface for AI agents in FastAPI projects, featuring agent endpoints, Server-Sent Events (SSE) streaming, and a stateless design.
---

# FastAPI Agent Interface

## Responsibility

This skill is responsible for creating endpoints that can be used to interact with AI agents or other long-running processes.

### Agent Endpoints

-   A dedicated router is created for agent-related endpoints (e.g., `/agent`).
-   These endpoints are designed to handle tasks that may take a longer time to complete, such as generating a response from a large language model.

### SSE (Server-Sent Events) Streaming

-   For long-running tasks, Server-Sent Events (SSE) are used to stream the response back to the client.
-   This provides a better user experience than a single, long-lived HTTP request.
-   A `StreamingResponse` from Starlette is used to send the events.

### Stateless Design

-   The agent endpoints are designed to be stateless, which is important for scalability.
-   Any state required for the agent's operation should be managed by the client or a separate stateful service (e.g., a Redis cache), not within the FastAPI application itself.
-   This ensures that any instance of the FastAPI application can handle any agent request.
