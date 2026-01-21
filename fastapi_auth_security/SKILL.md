---
name: fastapi_auth_security
description: This skill implements authentication and security features for FastAPI projects, including JWT, password hashing, and protected routes.
---

# FastAPI Authentication & Security

## Responsibility

This skill is responsible for securing the FastAPI application by implementing authentication and authorization mechanisms.

### JWT (JSON Web Tokens)

-   Authentication is handled using JWTs.
-   The `/login` endpoint takes a username and password and returns an access token.
-   The access token has a configurable expiration time.

### Password Hashing

-   Passwords are never stored in plaintext.
-   `passlib` with the `bcrypt` algorithm is used for hashing and verifying passwords.

### Protected Routes

-   Routes can be protected using a dependency that verifies the JWT and extracts the current user.
-   An `oauth2_scheme` is defined in the `core/security.py` module.
-   A `get_current_user` dependency can be added to any route to make it protected.

### Security Module (`core/security.py`)

The core security logic is encapsulated in the `app/core/security.py` module, which includes functions for:

-   Creating and verifying access tokens.
-   Hashing and verifying passwords.
-   Getting the current user from a token.
